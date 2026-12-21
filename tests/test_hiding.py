# Copyright (c) 2026 NightWorksIO
"""An answer holding a value the contract marks secret: printed without it, and otherwise the dict it arrived as."""

import copy
import dataclasses
import json
import logging
import pickle
import pprint
import traceback
import types
import typing

import pytest

from lemonfiber import SPOKEN_API_VERSION, Finished, Live, expect, parse_envelope, read_envelope
from lemonfiber import _hiding as hiding_module
from lemonfiber.contract import HIDDEN

if typing.TYPE_CHECKING:
    from collections.abc import Callable

    from lemonfiber.contract import Envelope

HELD = "the-key"
"""What stands for a secret's value in every answer here."""

ANOTHER = "another-key"

UNSHOWN = "(hidden)"

DATA: typing.Final[dict[str, object]] = {
    "name": "sonarr",
    "token": HELD,
    "keys": [{"name": "radarr", "secret": HELD}, [{"secret": {"inner": [HELD]}}], "plain"],
    "within": {"deeper": {"token": None, "until": 3}},
}

DOCUMENT: typing.Final[dict[str, object]] = {
    "api_version": SPOKEN_API_VERSION,
    "kind": "pull",
    "data": DATA,
    "host": "nas",
}


@pytest.fixture(autouse=True)
def marked(monkeypatch: pytest.MonkeyPatch) -> None:
    """Mark two properties of one kind, and one of another, as a contract would."""
    table = types.MappingProxyType(
        {"pull": frozenset({"token", "secret"}), "minted-key": frozenset({"until"})},
    )
    monkeypatch.setattr(hiding_module, "HIDDEN", table)


def answered() -> Envelope:
    """Return the document read as the envelope an answer arrives in."""
    return parse_envelope(json.dumps(DOCUMENT))


def data_of(envelope: Envelope) -> dict[str, object]:
    """Return an envelope's data as the dict it is."""
    return typing.cast("dict[str, object]", envelope["data"])


def logged(value: object) -> str:
    """Return the line a handler writes for a value logged with `%r` and with `%s`."""
    record = logging.LogRecord(
        "lemonfiber",
        logging.INFO,
        __file__,
        1,
        "answered %r, %s",
        (value, value),
        None,
    )
    return logging.Formatter("%(message)s").format(record)


def raised_over(value: object) -> str:
    """Return a traceback showing the variables of the frame that raised, `value` among them."""
    try:
        json.loads("")
    except ValueError as failed:
        return "".join(traceback.TracebackException.from_exception(failed, capture_locals=True).format())
    return str(value)


PRINTED: typing.Final[dict[str, Callable[[object], str]]] = {
    "repr": repr,
    "str": str,
    "an f-string": lambda value: f"{value}",
    "an f-string's repr": lambda value: f"{value!r}",
    "str.format": "{}".format,
    "a log line": logged,
    "pprint": pprint.pformat,
    "narrow pprint": lambda value: pprint.pformat(value, width=1),
    "a traceback's variables": raised_over,
}
"""Each way a value is turned into text for a person to read."""


def pickled(value: object) -> object:
    """Return a value pickled and read back."""
    return pickle.loads(pickle.dumps(value))


def its_copy(value: dict[str, object]) -> dict[str, object]:
    """Return a dict's own copy of itself."""
    return value.copy()


HOLDING: typing.Final[dict[str, Callable[[Envelope], object]]] = {
    "the envelope": lambda envelope: envelope,
    "its data": data_of,
    "a list of it": lambda envelope: [envelope],
    "a dict of it": lambda envelope: {"answer": envelope},
    "a list in it": lambda envelope: data_of(envelope)["keys"],
    "a dataclass": Live,
    "a job": lambda envelope: Finished("5c63", envelope),
    "a dataclass as a dict": lambda envelope: dataclasses.asdict(Live(envelope)),
    "a copy": copy.copy,
    "a deep copy": copy.deepcopy,
    "a copy of its data": lambda envelope: its_copy(data_of(envelope)),
    "a pickled one": pickled,
}
"""Each thing an answer is held in when it is printed."""


@pytest.mark.parametrize("printed", PRINTED.values(), ids=PRINTED)
@pytest.mark.parametrize("holding", HOLDING.values(), ids=HOLDING)
def test_no_way_of_printing_an_answer_shows_a_marked_value(
    printed: Callable[[object], str],
    holding: Callable[[Envelope], object],
) -> None:
    written = printed(holding(answered()))
    assert HELD not in written
    assert UNSHOWN in written
    assert "radarr" in written


def test_an_object_is_printed_as_the_dict_it_is_but_for_the_marked_values() -> None:
    data = data_of(answered())
    assert repr(data["keys"]) == (
        "[{'name': 'radarr', 'secret': '(hidden)'}, [{'secret': '(hidden)'}], 'plain']"
    )
    assert repr(data["within"]) == "{'deeper': {'token': '(hidden)', 'until': 3}}"
    assert list(data) == list(DATA)
    assert repr(answered()).endswith(", 'host': 'nas'}")


def test_an_answer_is_equal_to_the_document_it_was_read_from() -> None:
    envelope = answered()
    assert envelope == DOCUMENT
    assert envelope["data"] != {**DATA, "token": ANOTHER}


def test_an_answer_is_written_as_json_whole() -> None:
    assert json.dumps(answered()) == json.dumps(DOCUMENT)
    assert json.dumps(answered(), indent=2, sort_keys=True) == json.dumps(DOCUMENT, indent=2, sort_keys=True)


def test_a_marked_value_is_read_by_its_key() -> None:
    data = data_of(expect(answered(), "pull"))
    assert data["token"] == HELD
    assert data.get("token") == HELD
    assert isinstance(data, dict)
    assert dict(data) == DATA


@pytest.mark.parametrize("protocol", range(pickle.HIGHEST_PROTOCOL + 1))
def test_an_answer_is_pickled_and_read_back_whole(protocol: int) -> None:
    back = pickle.loads(pickle.dumps(answered(), protocol))
    assert back == DOCUMENT
    assert HELD not in repr(back)


def shallow(value: dict[str, object]) -> dict[str, object]:
    """Return a shallow copy."""
    return copy.copy(value)


def deep(value: dict[str, object]) -> dict[str, object]:
    """Return a deep copy."""
    return copy.deepcopy(value)


@pytest.mark.parametrize("copied", [shallow, deep, its_copy])
def test_a_copy_is_equal_and_changes_apart(
    copied: Callable[[dict[str, object]], dict[str, object]],
) -> None:
    data = data_of(answered())
    other = copied(data)
    assert other == data
    other["token"] = ANOTHER
    assert data["token"] == HELD


def test_a_copy_hides_what_its_original_hides_and_nothing_more() -> None:
    data = data_of(answered())
    assert "'name': 'sonarr'" in repr(data.copy())
    data["until"] = 3
    assert repr(data.copy()) == repr(data)
    assert "'until': 3}" in repr(data)


def test_an_object_built_anew_hides_what_any_kind_marks() -> None:
    built = type(data_of(answered()))([("token", HELD), ("until", 3), ("name", "tv")])
    assert repr(built) == "{'token': '(hidden)', 'until': '(hidden)', 'name': 'tv'}"
    assert repr(type(built)()) == "{}"


def test_a_property_set_later_is_hidden_where_its_object_held_a_marked_one() -> None:
    data = data_of(answered())
    data["secret"] = HELD
    assert HELD not in repr(data)


def test_the_document_read_is_left_as_it_was() -> None:
    document = copy.deepcopy(DOCUMENT)
    envelope = read_envelope(document)
    data_of(envelope)["token"] = ANOTHER
    assert document == DOCUMENT
    assert type(document["data"]) is dict


def test_an_object_holding_no_marked_property_is_a_plain_dict() -> None:
    envelope = answered()
    assert type(envelope) is dict
    assert type(data_of(envelope)["within"]) is dict


def test_a_kind_marking_nothing_is_handed_over_as_it_arrived() -> None:
    document = {**DOCUMENT, "kind": "status"}
    assert read_envelope(document) is document


@pytest.mark.parametrize("data", [None, HELD, 3, [], {}])
def test_data_that_holds_no_object_is_handed_over_as_it_arrived(data: object) -> None:
    assert read_envelope({**DOCUMENT, "data": data})["data"] == data


def test_an_answer_nested_deeper_than_python_recurses_is_read() -> None:
    nested: object = {"token": HELD}
    for _ in range(20_000):
        nested = [nested]
    found: object = read_envelope({**DOCUMENT, "data": nested})["data"]
    while isinstance(found, list):
        found = typing.cast("list[object]", found)[0]
    assert repr(found) == "{'token': '(hidden)'}"


def test_the_table_is_handed_on_with_the_contract() -> None:
    assert isinstance(HIDDEN, types.MappingProxyType)
