# Copyright (c) 2026 NightWorksIO
"""The `text/event-stream` wire format, read a chunk at a time as the HTML standard reads it."""

import re
from dataclasses import dataclass
from typing import Final

from lemonfiber.problems import (
    EventTooLargeError,
    HeldTooMuchError,
    IdUnsendableError,
    LineTooLongError,
    StreamLimitError,
)

SIXTEEN_MIB: Final = 16 * 1024 * 1024
"""The most bytes a line, and the data of an event, may hold by default; twice it may be held at once."""

MOST_RETRY: Final = 2**53 - 1
"""The longest reconnection time a `retry` field may ask for, in milliseconds; a longer one is ignored."""

BOM: Final = b"\xef\xbb\xbf"
"""The byte order mark, which a stream may open with and which is no part of its first line."""

MESSAGE: Final = "message"
"""The name of an event whose stream named none."""

LINE_END: Final = re.compile(rb"\r\n|\r|\n")
"""What ends a line: a carriage return and a line feed, either alone, or the two together."""

FEED: Final = ord("\n")

SENDABLE: Final = re.compile(r"(?:[\x21-\x7e](?:[\t\x20-\x7e]*[\x21-\x7e])?)?")
"""An id a `Last-Event-ID` header carries as it is: ASCII, no control byte but a tab, and no space or tab at an end."""

ENCODING: Final = "utf-8"
"""What the stream is written in; a sequence it cannot decode is read as the replacement character."""


@dataclass(frozen=True, slots=True)
class StreamLimits:
    """What a stream may make its reader do: the most bytes it holds, and the longest it waits to reopen."""

    line: int = SIXTEEN_MIB
    """The most bytes one line may hold, its end not counted."""
    event: int = SIXTEEN_MIB
    """The most bytes one event's data may hold, its lines joined with a line feed."""
    held: int = 2 * SIXTEEN_MIB
    """The most bytes held at once: the line being read, and the data and name of the event being gathered."""
    longest_wait: float = 30.0
    """The most seconds waited before a broken stream is reopened, whatever reconnection time the stream asked for."""


DEFAULT_LIMITS: Final = StreamLimits()
"""The limits a stream is read within where none are given."""


@dataclass(frozen=True, slots=True)
class Event:
    """One event as the stream dispatched it: the last id set, its name and its data."""

    id: str | None
    name: str
    data: str


def sendable(last_event_id: str) -> bool:
    """Return whether an id can be sent back in a `Last-Event-ID` header as it is."""
    return SENDABLE.fullmatch(last_event_id) is not None


def milliseconds(value: bytes) -> int | None:
    """Return a `retry` value as milliseconds: ASCII digits alone, at most `MOST_RETRY`; otherwise nothing."""
    if not value.isdigit():
        return None
    digits = value.lstrip(b"0")
    if len(digits) > len(str(MOST_RETRY)):
        return None
    asked = int(digits or b"0")
    return asked if asked <= MOST_RETRY else None


class Parser:
    """Reads the bytes of one opening of the stream, in whatever chunks they arrive, into events.

    A chunk may end inside a line, a character, a line end or the byte order
    mark, so the start of a line is held until its end arrives and an event
    until a blank line ends it. A carriage return ends its line at once, and a
    line feed right after it is the same line end. A whole line is decoded as
    UTF-8, each sequence that is not UTF-8 read as the replacement character.

    Nothing is held past `limits`: the first byte that passes one refuses the
    stream with the error naming it, and every later chunk is refused the same.
    """

    def __init__(
        self,
        *,
        limits: StreamLimits = DEFAULT_LIMITS,
        last_event_id: str | None = None,
        retry: int | None = None,
    ) -> None:
        """Start an opening resuming from `last_event_id` and the `retry` milliseconds asked before, where given.

        Raises `IdUnsendableError` where `last_event_id` cannot be sent back in a header.
        """
        resumed = last_event_id or ""
        if not sendable(resumed):
            raise IdUnsendableError
        self._limits = limits
        self._pending = bytearray()
        self._opening = True
        self._after_return = False
        self._data = bytearray()
        self._name = bytearray()
        self._id = resumed.encode()
        self._last_event_id = resumed
        self._retry = retry
        self._refused: StreamLimitError | None = None

    @property
    def last_event_id(self) -> str | None:
        """The id the last blank line set that a `Last-Event-ID` header can carry, or none where there is none."""
        return self._last_event_id or None

    @property
    def retry(self) -> int | None:
        """The reconnection time the stream asked for, in milliseconds, or none where it asked for none."""
        return self._retry

    def push(self, chunk: bytes) -> list[Event]:
        """Return the events this chunk completes, in order.

        Raises `LineTooLongError`, `EventTooLargeError` or `HeldTooMuchError` at the
        first byte that passes a limit, and the same for every chunk after it.
        """
        if self._refused is not None:
            raise self._refused
        events: list[Event] = []
        try:
            self._read(chunk, events)
        except StreamLimitError as refused:
            self._refused = refused
            raise
        return events

    def _read(self, chunk: bytes, events: list[Event]) -> None:
        if not self._opening:
            self._lines(chunk, events)
            return
        self._pending += chunk
        if BOM.startswith(self._pending):
            return
        self._opening = False
        opened = bytes(self._pending).removeprefix(BOM)
        self._pending = bytearray()
        self._lines(opened, events)

    def _lines(self, chunk: bytes, events: list[Event]) -> None:
        if self._after_return and chunk:
            self._after_return = False
            chunk = chunk.removeprefix(b"\n")
        *whole, rest = LINE_END.split(chunk)
        if whole:
            self._after_return = chunk.endswith(b"\r")
            if self._pending:
                whole[0] = bytes(self._pending) + whole[0]
                self._pending = bytearray()
            for line in whole:
                self._within(len(line))
                self._line(line, events)
        self._pending += rest
        self._within(len(self._pending))

    def _within(self, length: int) -> None:
        """Refuse a line of `length` bytes, whole or arriving, past a limit, naming the one it passed first."""
        room = self._limits.held - len(self._data) - len(self._name)
        too_long = length > self._limits.line
        too_much = length > room
        if too_much and (not too_long or room < self._limits.line):
            raise HeldTooMuchError(self._limits.held)
        if too_long:
            raise LineTooLongError(self._limits.line)

    def _line(self, line: bytes, events: list[Event]) -> None:
        if not line:
            self._dispatch(events)
            return
        field, colon, value = line.partition(b":")
        if colon and not field:
            return
        value = value.removeprefix(b" ")
        if field == b"event":
            self._name = bytearray(value)
        elif field == b"data":
            if len(self._data) + len(value) > self._limits.event:
                raise EventTooLargeError(self._limits.event)
            self._data += value
            self._data.append(FEED)
        elif field == b"id" and b"\0" not in value:
            self._id = value
        elif field == b"retry" and (asked := milliseconds(value)) is not None:
            self._retry = asked

    def _dispatch(self, events: list[Event]) -> None:
        """End an event at a blank line: set the id to resume from, and dispatch the event where it gathered data."""
        id_ = self._id.decode(ENCODING, errors="replace")
        if id_ != self._last_event_id and sendable(id_):
            self._last_event_id = id_
        name, self._name = self._name, bytearray()
        data, self._data = self._data, bytearray()
        if not data:
            return
        events.append(
            Event(
                id_ or None,
                name.decode(ENCODING, errors="replace") if name else MESSAGE,
                data[:-1].decode(ENCODING, errors="replace"),
            ),
        )
