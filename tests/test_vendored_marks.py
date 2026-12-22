# Copyright (c) 2026 NightWorksIO
"""The marks the vendored contract carries, read from its files, and hidden by what was generated from it."""

import dataclasses
import functools
import json
import logging
import pathlib
import typing

from lemonfiber import SPOKEN_API_VERSION, contract, read_envelope
from lemonfiber._hiding import UNSHOWN
from lemonfiber.contract import ACTIONS, HIDDEN, KINDS, ActionRequest
from scripts.contract_sync import DIRECTORY

VENDORED = pathlib.Path(__file__).resolve().parent.parent / DIRECTORY
"""The contract the package was generated from, as a directory of files an index names."""

MARK = "x-lemonfiber-secret"

HELD = "the-key"
"""What stands for a secret's value here."""

NAMED = "sonarr"

KEYED = "radarr"


@functools.cache
def read(path: pathlib.Path) -> object:
    """Return a file of the vendored contract, decoded."""
    return json.loads(path.read_text(encoding="utf-8"))


def listed(part: str) -> dict[str, str]:
    """Return what the vendored index lists under one part, each name to the file describing it."""
    index = typing.cast("dict[str, object]", read(VENDORED / "index.json"))
    return typing.cast("dict[str, str]", index[part])


def is_marked(schema: object) -> bool:
    """Tell whether a schema carries the mark as true."""
    return isinstance(schema, dict) and typing.cast("dict[str, object]", schema).get(MARK) is True


def marked_within(node: object, at: pathlib.Path, seen: set[pathlib.Path]) -> set[str]:
    """Return the name of every property marked in a schema and in every file it refers to, each file read once."""
    if isinstance(node, list):
        return set[str]().union(*(marked_within(one, at, seen) for one in typing.cast("list[object]", node)))
    if not isinstance(node, dict):
        return set()
    schema = typing.cast("dict[str, object]", node)
    properties = schema.get("properties")
    found = (
        {name for name, one in typing.cast("dict[str, object]", properties).items() if is_marked(one)}
        if isinstance(properties, dict)
        else set[str]()
    )
    reference = schema.get("$ref")
    if isinstance(reference, str):
        target = (at.parent / reference).resolve()
        if target not in seen:
            seen.add(target)
            found |= marked_within(read(target), target, seen)
    return found.union(*(marked_within(one, at, seen) for one in schema.values()))


def marked_by_kind() -> dict[str, set[str]]:
    """Return each kind the vendored contract marks a property of, to the name of every property it marks."""
    marked: dict[str, set[str]] = {}
    for kind, file in listed("kinds").items():
        path = (VENDORED / file).resolve()
        names = marked_within(read(path), path, {path})
        if names:
            marked[kind] = names
    return marked


def marked_by_action() -> dict[str, list[str]]:
    """Return each action the vendored contract marks an argument of, to the name of every argument it marks."""
    marked: dict[str, list[str]] = {}
    for action, file in listed("actions").items():
        described = typing.cast("dict[str, list[dict[str, object]]]", read(VENDORED / file))
        names = sorted(str(one["name"]) for one in described["arguments"] if is_marked(one["type"]))
        if names:
            marked[action] = names
    return marked


def requests() -> dict[str, type[ActionRequest]]:
    """Return every request the package exports, by the action it is posted to."""
    return {
        one.ACTION: one
        for one in vars(contract).values()
        if isinstance(one, type) and issubclass(one, ActionRequest) and one is not ActionRequest
    }


def concealed(request: type[ActionRequest]) -> list[str]:
    """Return the name the contract gives every argument a request leaves out of what it is printed as."""
    return sorted(one.name.removesuffix("_") for one in dataclasses.fields(request) if not one.repr)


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


def printed(value: object) -> list[str]:
    """Return each way a value is printed for a person to read."""
    return [repr(value), str(value), f"{value}", logged(value)]


def test_the_vendored_contract_lists_every_kind_and_action_the_package_was_generated_with() -> None:
    assert set(listed("kinds")) == KINDS
    assert set(listed("actions")) == set(ACTIONS)
    assert set(requests()) == set(ACTIONS)


def test_the_generated_table_hides_every_property_the_vendored_contract_marks_on_each_kind() -> None:
    marked = marked_by_kind()
    assert len(marked) > 0
    assert set(HIDDEN) <= KINDS
    assert dict(HIDDEN) == marked


def test_an_answer_of_each_kind_the_vendored_contract_marks_is_printed_without_its_secrets() -> None:
    marked = marked_by_kind()
    assert len(marked) > 0
    for kind, names in marked.items():
        held = dict.fromkeys(names, HELD)
        data = {"name": NAMED, **held, "keys": [{"name": KEYED, **held}]}
        envelope = read_envelope({"api_version": SPOKEN_API_VERSION, "kind": kind, "data": data})
        for written in printed(envelope):
            assert HELD not in written
            assert UNSHOWN in written, kind
            assert NAMED in written, kind
            assert KEYED in written, kind
        assert envelope["data"] == data, kind


def test_the_generated_requests_leave_out_every_argument_the_vendored_contract_marks() -> None:
    marked = marked_by_action()
    assert len(marked) > 0
    leaving_out = {action: names for action, request in requests().items() if (names := concealed(request))}
    assert leaving_out == marked


def test_a_request_of_each_action_the_vendored_contract_marks_is_printed_without_its_secrets() -> None:
    marked = marked_by_action()
    assert len(marked) > 0
    generated = requests()
    for action, names in marked.items():
        request = generated[action]
        fields = [one.name for one in dataclasses.fields(request)]
        given: dict[str, object] = {
            name: HELD if name.removesuffix("_") in names else f"plain-{name}" for name in fields
        }
        asked = request(**given)
        shown = ", ".join(f"{name}={given[name]!r}" for name in fields if given[name] != HELD)
        for written in printed(asked):
            assert HELD not in written
            assert f"{request.__qualname__}({shown})" in written, action
        assert asked.arguments() == {name.removesuffix("_"): value for name, value in given.items()}, action
