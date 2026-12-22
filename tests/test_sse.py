# Copyright (c) 2026 NightWorksIO
"""Reading the event-stream format a chunk at a time."""

import time

import pytest

from lemonfiber import (
    EventTooLargeError,
    HeldTooMuchError,
    IdUnsendableError,
    LineTooLongError,
    StreamLimits,
    UnreadableResponseError,
)
from lemonfiber._sse import MOST_RETRY, SIXTEEN_MIB, Event, Parser


def test_an_event_is_its_id_name_and_data() -> None:
    assert Parser().push(b"id: 1\nevent: status\ndata: {}\n\n") == [Event("1", "status", "{}")]


def test_an_event_without_a_name_is_a_message_and_without_an_id_has_none() -> None:
    assert Parser().push(b"data: x\n\n") == [Event(None, "message", "x")]


def test_lines_of_data_join_with_a_line_break() -> None:
    assert Parser().push(b"data: a\ndata: b\n\n") == [Event(None, "message", "a\nb")]


@pytest.mark.parametrize("ending", [b"\r\n", b"\r", b"\n"])
def test_each_line_ending_ends_a_line(ending: bytes) -> None:
    chunk = ending.join([b"id: 2", b"data:  spaced", b"", b""]) + b": next"
    assert Parser().push(chunk) == [Event("2", "message", " spaced")]


def test_a_carriage_return_at_the_end_of_a_chunk_waits_for_what_follows() -> None:
    parser = Parser()
    assert parser.push(b"data: a\r") == []
    assert parser.push(b"\n\r\n") == [Event(None, "message", "a")]


def test_a_comment_and_an_unknown_field_carry_nothing() -> None:
    assert Parser().push(b": heartbeat\n\nretry: 10\nfield\ndata: y\n\n") == [Event(None, "message", "y")]


def test_a_blank_line_with_nothing_gathered_is_no_event() -> None:
    assert Parser().push(b"\n\nid: 3\n\n") == []


def test_a_character_split_across_chunks_arrives_whole() -> None:
    parser = Parser()
    encoded = "data: café\n\n".encode()
    assert parser.push(encoded[:10]) == []
    assert parser.push(encoded[10:]) == [Event(None, "message", "café")]


def test_a_long_line_arriving_in_small_chunks_is_read_in_time_proportional_to_it() -> None:
    parser = Parser()
    started = time.monotonic()
    for _ in range(2048):
        parser.push(b"x" * 128)
    assert parser.push(b"\n\n") == []
    many = parser.push(b"data: 1\n\n" * 20000)
    assert len(many) == 20000
    assert time.monotonic() - started < 2.0


def test_a_sequence_that_is_not_utf8_arrives_as_the_replacement_character() -> None:
    assert Parser().push(b"data: a\xffb\n\n") == [Event(None, "message", "a�b")]


def test_a_line_ended_by_a_carriage_return_alone_is_read_at_once() -> None:
    assert Parser().push(b"data: a\r\rx") == [Event(None, "message", "a")]


def test_a_carriage_return_and_line_feed_split_across_chunks_end_one_line() -> None:
    parser = Parser()
    assert parser.push(b"data: a\r") == []
    assert parser.push(b"\n") == []
    assert parser.push(b"data: b\n\n") == [Event(None, "message", "a\nb")]


def test_the_limits_are_sixteen_mib_a_line_and_an_event_and_thirty_two_held() -> None:
    assert SIXTEEN_MIB == 16 * 1024 * 1024
    assert StreamLimits() == StreamLimits(
        line=SIXTEEN_MIB,
        event=SIXTEEN_MIB,
        held=2 * SIXTEEN_MIB,
        longest_wait=30.0,
    )


def test_an_event_may_be_megabytes() -> None:
    assert Parser().push(b"data: " + b"x" * (4 * 1024 * 1024) + b"\n\n")[0].data == "x" * (4 * 1024 * 1024)


def test_a_carriage_return_ending_a_chunk_ends_its_line_at_once() -> None:
    assert Parser().push(b"data: a\n\r") == [Event(None, "message", "a")]


@pytest.mark.parametrize(
    ("limits", "stream", "refusal", "said"),
    [
        (
            StreamLimits(line=10),
            b"data: 12345",
            LineTooLongError,
            "the stream has a line longer than 10 bytes",
        ),
        (StreamLimits(line=1), b"da", LineTooLongError, "the stream has a line longer than 1 byte"),
        (
            StreamLimits(event=10),
            b"data: 12345\ndata: 12345\n",
            EventTooLargeError,
            "the stream has an event larger than 10 bytes",
        ),
        (
            StreamLimits(event=1),
            b"data: 12\n",
            EventTooLargeError,
            "the stream has an event larger than 1 byte",
        ),
        (
            StreamLimits(held=20),
            b"data: 1234567890\ndata: 1234",
            HeldTooMuchError,
            "the stream asks to hold more than 20 bytes",
        ),
        (StreamLimits(held=1), b"da", HeldTooMuchError, "the stream asks to hold more than 1 byte"),
    ],
)
def test_a_stream_past_a_limit_is_refused_naming_it_and_refused_again_after(
    limits: StreamLimits,
    stream: bytes,
    refusal: type[UnreadableResponseError],
    said: str,
) -> None:
    parser = Parser(limits=limits)
    with pytest.raises(refusal) as refused:
        parser.push(stream)
    assert refused.value.what == said
    assert str(refused.value) == f"That answer did not come from lemonfiber: {said}."
    with pytest.raises(refusal) as again:
        parser.push(b"\n\n")
    assert again.value is refused.value


def test_each_refusal_carries_its_kind_and_its_limit() -> None:
    assert (LineTooLongError(3).kind, LineTooLongError(3).limit) == ("line_too_long", 3)
    assert (EventTooLargeError(4).kind, EventTooLargeError(4).limit) == ("event_too_large", 4)
    assert (HeldTooMuchError(5).kind, HeldTooMuchError(5).limit) == ("held_too_much", 5)
    assert IdUnsendableError().kind == "id_unsendable"


@pytest.mark.parametrize("kept", ["a\nb", "a\rb", "a\0b", "\t7", "7\t", "a\x7fb", "été"])
def test_an_id_no_header_carries_is_refused_to_resume_from(kept: str) -> None:
    with pytest.raises(IdUnsendableError) as refused:
        Parser(last_event_id=kept)
    assert str(refused.value) == (
        "The id to resume the live stream from cannot be sent back in a Last-Event-ID header: it holds a "
        "control character, a space or tab at either end, or a character past ASCII."
    )


def test_an_id_with_a_tab_or_space_inside_is_resumed_from() -> None:
    assert Parser(last_event_id="a\tb c").last_event_id == "a\tb c"


def test_a_retry_of_many_leading_zeros_is_read_as_its_value() -> None:
    parser = Parser()
    parser.push(b"retry: " + b"0" * 5000 + b"12\n")
    assert parser.retry == 12


def test_a_retry_of_more_digits_than_the_longest_is_ignored() -> None:
    parser = Parser()
    parser.push(b"retry: " + b"9" * 5000 + b"\nretry: " + str(MOST_RETRY).encode() + b"0\n")
    assert parser.retry is None
