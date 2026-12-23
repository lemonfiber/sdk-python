# Copyright (c) 2026 NightWorksIO
"""Lunarlight's event-stream cases, vendored under `vectors/`, each read as every way of cutting it into chunks."""

import base64
import itertools
import json
import pathlib
from typing import TYPE_CHECKING, cast

import pytest

from lemonfiber._sse import DEFAULT_LIMITS, Parser, StreamLimits
from lemonfiber.problems import IdUnsendableError, StreamLimitError

if TYPE_CHECKING:
    from collections.abc import Iterator

CASES = pathlib.Path(__file__).resolve().parent.parent / "vectors/sse/parse"
VENDORED = 94
"""How many cases `vectors/VERSION`'s commit holds."""
EVERY_WAY = 12
"""The longest stream read cut in every way there is."""

type Fields = dict[str, object]


def cases() -> list[pathlib.Path]:
    """Return every vendored case, in order."""
    return sorted(CASES.rglob("*.json"))


def stream(given: Fields) -> bytes:
    """Return the stream a case gives, as its text or as its bytes."""
    if "stream_base64" in given:
        return base64.b64decode(cast("str", given["stream_base64"]))
    return cast("str", given["stream"]).encode()


def splits(length: int) -> Iterator[tuple[int, ...]]:
    """Yield the places a stream is cut at: none, before every byte, at each byte, and every way where it is short."""
    places = range(1, length)
    yield ()
    yield tuple(places)
    for place in places:
        yield (place,)
    if length <= EVERY_WAY:
        for count in range(2, length - 1):
            yield from itertools.combinations(places, count)


def answer(given: Fields, chunks: list[bytes]) -> Fields:
    """Return what reading the chunks answers, in the cases' own shape."""
    limits = cast("dict[str, int] | None", given.get("limits"))
    try:
        parser = Parser(
            limits=StreamLimits(**limits) if limits is not None else DEFAULT_LIMITS,
            last_event_id=cast("str | None", given.get("last_event_id")),
            retry=cast("int | None", given.get("retry")),
        )
    except IdUnsendableError as refused:
        return {"error": refused.kind}
    events: list[Fields] = []
    try:
        for chunk in chunks:
            events.extend({"name": one.name, "data": one.data, "id": one.id} for one in parser.push(chunk))
    except StreamLimitError as refused:
        return {"error": refused.kind}
    return {"ok": {"events": events, "last_event_id": parser.last_event_id, "retry": parser.retry}}


def test_every_case_the_commit_holds_is_vendored() -> None:
    assert len(cases()) == VENDORED


@pytest.mark.parametrize("path", cases(), ids=lambda path: path.relative_to(CASES).with_suffix("").as_posix())
def test_each_case_is_answered_as_it_expects_however_it_is_cut(path: pathlib.Path) -> None:
    case = cast("Fields", json.loads(path.read_text(encoding="utf-8")))
    given = cast("Fields", case["input"])
    whole = stream(given)
    for places in splits(len(whole)):
        edges = [0, *places, len(whole)]
        chunks = [whole[start:end] for start, end in itertools.pairwise(edges)]
        assert answer(given, chunks) == case["expect"], places
