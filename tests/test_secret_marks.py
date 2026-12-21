# Copyright (c) 2026 NightWorksIO
"""Generating from an artefact that marks where a value is a secret, and refusing a mark nothing could honour."""

import json
import typing

import pytest

from lemonfiber import SPOKEN_API_VERSION, read_envelope
from lemonfiber import _hiding as hiding_module
from scripts.contract_generator import run
from scripts.contract_sync import DIRECTORY
from tests.generating import artefact, generated, kind, load, refusal, source, write, write_directory

if typing.TYPE_CHECKING:
    import pathlib

Schema = dict[str, object]

HELD = "the-key"
"""What stands for a secret's value here."""

MARK = "x-lemonfiber-secret"

TEXT: typing.Final[Schema] = {"type": "string"}

ONLY = f"is marked {MARK}, which only a kind's property or an action's argument may be"


def text(*, mark: object = True) -> Schema:
    """Return the schema of a text carrying the mark."""
    return {"type": "string", MARK: mark}


def shaped(properties: Schema, **beside: object) -> Schema:
    """Return an object's schema."""
    return {"type": "object", "properties": properties, **beside}


def acting(arguments: Schema, definitions: Schema | None = None) -> Schema:
    """Return one action's description, taking these arguments."""
    listed = [{"name": name, "type": schema} for name, schema in arguments.items()]
    described: Schema = {"action": "grant", "arguments": listed, "consent": [], "rehearsal": False}
    return described if definitions is None else {**described, "$defs": definitions}


def whole(data: object, definitions: Schema | None = None, action: Schema | None = None) -> Schema:
    """Return an artefact of one kind carrying this data, beside a kind of plain text and at most one action."""
    described = artefact({"admission": kind(data, definitions), "pull": kind(TEXT)})
    return described if action is None else {**described, "actions": {"grant": action}}


def test_each_property_marked_is_hidden_for_every_kind_carrying_it(tmp_path: pathlib.Path) -> None:
    pair: Schema = {"Pair": shaped({"code": text(), "name": TEXT})}
    code = {"Code": TEXT}
    variants = [shaped({"by": {"const": "key"}, "key": text()}), shaped({"by": {"const": "none"}})]
    kinds: Schema = {
        "paired": kind({"$ref": "#/$defs/Pair"}, pair),
        "admission": kind(
            shaped(
                {
                    "pairs": {"type": "array", "items": {"$ref": "#/$defs/Pair"}},
                    "token": {"$ref": "#/$defs/Code", MARK: True},
                    "every": {"type": "object", "additionalProperties": TEXT, MARK: True},
                    "how": {"oneOf": variants},
                    "until": text(mark=False),
                },
            ),
            {**pair, **code},
        ),
        "beside": kind({**shaped({"held": text()}), "oneOf": variants}),
        "pull": kind(TEXT),
    }
    module = generated(tmp_path, artefact(kinds))
    assert dict(module.HIDDEN) == {
        "admission": {"code", "every", "key", "token"},
        "beside": {"held", "key"},
        "paired": {"code"},
    }
    assert module.AdmissionData.__annotations__["until"] == typing.NotRequired[str]


def test_an_artefact_marking_nothing_hides_nothing(tmp_path: pathlib.Path) -> None:
    assert dict(generated(tmp_path, whole(shaped({"token": TEXT}))).HIDDEN) == {}


def test_a_mark_changes_no_shape(tmp_path: pathlib.Path) -> None:
    for marked, name in ((True, "marked"), (False, "unmarked")):
        write(tmp_path / name, whole(shaped({"token": text(mark=marked)})))
        assert run(tmp_path / name) == 0
    shape = ("kinds", "admission.py")
    assert source(tmp_path / "marked", *shape) == source(tmp_path / "unmarked", *shape)


def test_a_marked_artefact_hides_the_same_from_either_layout(tmp_path: pathlib.Path) -> None:
    token = {"$ref": "#/$defs/Token", MARK: True}
    described = whole(shaped({"token": token}), {"Token": TEXT}, acting({"password": text()}))
    write(tmp_path / "single", described)
    write_directory(tmp_path / "split", described)
    for layout in ("single", "split"):
        assert run(tmp_path / layout) == 0
        module = load(tmp_path / layout)
        assert dict(module.HIDDEN) == {"admission": {"token"}}
        assert repr(module.GrantAction(password=HELD)) == "GrantAction()"


@pytest.mark.parametrize("marked", [shaped({"password": text()}), text(), text(mark="yes")])
def test_a_mark_in_a_request_body_is_passed_over(tmp_path: pathlib.Path, marked: Schema) -> None:
    described = whole(TEXT)
    write(tmp_path / "single", {**described, "bodies": {"/api/session": marked}})
    write_directory(tmp_path / "split", described)
    index = tmp_path / "split" / DIRECTORY / "index.json"
    named = {
        **json.loads(index.read_text(encoding="utf-8")),
        "bodies": {"/api/session": "bodies/session.json"},
    }
    index.write_text(json.dumps(named), encoding="utf-8")
    (index.parent / "bodies").mkdir()
    (index.parent / "bodies" / "session.json").write_text(json.dumps(marked), encoding="utf-8")
    for layout in ("single", "split"):
        assert run(tmp_path / layout) == 0
        assert dict(load(tmp_path / layout).HIDDEN) == {}


def test_an_answer_is_printed_without_what_its_contract_marks(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    module = generated(tmp_path, whole(shaped({"token": text(), "until": {"type": "integer"}})))
    monkeypatch.setattr(hiding_module, "HIDDEN", module.HIDDEN)
    document = {"api_version": SPOKEN_API_VERSION, "kind": "admission", "data": {"token": HELD, "until": 3}}
    assert repr(read_envelope(document)["data"]) == "{'token': '(hidden)', 'until': 3}"


def test_a_marked_argument_is_left_out_of_what_its_request_is_printed_as(tmp_path: pathlib.Path) -> None:
    arguments: Schema = {
        "name": TEXT,
        "password": text(),
        "code": {"type": ["string", "null"], "default": None, MARK: True},
        "inputs": {"type": "array", "items": TEXT, "default": [], MARK: True},
        "token": {"$ref": "#/$defs/Token", MARK: True},
        "offer": {"type": ["string", "null"], "default": None, MARK: False},
    }
    module = generated(tmp_path, whole(TEXT, action=acting(arguments, {"Token": TEXT})))
    asked = module.GrantAction(name="tv", password=HELD, code=HELD, inputs=[HELD], token=HELD)
    assert repr(asked) == str(asked) == "GrantAction(name='tv', offer=None)"
    assert asked.arguments() == {
        "name": "tv",
        "password": HELD,
        "code": HELD,
        "inputs": [HELD],
        "token": HELD,
        "offer": None,
    }
    spare = module.GrantAction(name="tv", password=HELD, token=HELD)
    assert (spare.code, spare.inputs) == (None, [])
    assert spare.inputs is not module.GrantAction(name="tv", password=HELD, token=HELD).inputs
    with pytest.raises(TypeError, match="password"):
        module.GrantAction(name="tv", token=HELD)


def at_the_envelope(schema: Schema) -> Schema:
    """Return an artefact whose one kind has this for its envelope, over what an envelope's schema is."""
    return artefact({"admission": {**kind(TEXT), **schema}})


MISPLACED: typing.Final[dict[str, tuple[Schema, str]]] = {
    "a kind's data": (whole(text()), f"the envelope of `admission` property `data` {ONLY}"),
    "a kind": (at_the_envelope({MARK: True}), f"the envelope of `admission` {ONLY}"),
    "a definition": (whole(TEXT, {"Token": text()}), f"`Token`, defined by `admission` {ONLY}"),
    "a definition, as false": (
        whole(TEXT, {"Token": text(mark=False)}),
        f"`Token`, defined by `admission` {ONLY}",
    ),
    "a list's items": (
        whole(shaped({"tokens": {"type": "array", "items": text()}})),
        f"property `data` property `tokens` items {ONLY}",
    ),
    "a map's values": (
        whole(shaped({"tokens": {"type": "object", "additionalProperties": text()}})),
        f"property `data` property `tokens` values {ONLY}",
    ),
    "a branch of a union": (
        whole(shaped({"token": {"anyOf": [text(), {"type": "null"}]}})),
        f"property `data` property `token` anyOf/0 {ONLY}",
    ),
    "a property of a map beside the fields": (
        whole(shaped({"name": TEXT}, additionalProperties=shaped({"token": text()}))),
        f"the envelope of `admission`/properties/data/additionalProperties/properties/token {ONLY}",
    ),
    "a property of what is not an object": (
        whole(TEXT, {"Token": {"type": "string", "properties": {"token": text()}}}),
        f"`Token`, defined by `admission`/properties/token {ONLY}",
    ),
    "a property of a posted definition": (
        whole(TEXT, action=acting({"pair": {"$ref": "#/$defs/Pair"}}, {"Pair": shaped({"code": text()})})),
        (
            f"`Pair`, defined by `/api/actions/grant` property `code` {ONLY}: /api/actions/grant is posted with it "
            "inside an argument, and a request leaves only whole arguments out of what it is printed as"
        ),
    ),
    "a property a kind and an action share": (
        whole(
            {"$ref": "#/$defs/Pair"},
            {"Pair": shaped({"code": text()})},
            acting({"pair": {"$ref": "#/$defs/Pair"}}, {"Pair": shaped({"code": text()})}),
        ),
        f"`Pair`, defined by `admission` property `code` {ONLY}: /api/actions/grant is posted with it",
    ),
    "a property of an argument": (
        whole(TEXT, action=acting({"pair": shaped({"code": text()})})),
        f"the action `grant` argument `pair` property `code` {ONLY}: /api/actions/grant is posted with it",
    ),
    "an argument's items": (
        whole(TEXT, action=acting({"tokens": {"type": "array", "items": text()}})),
        f"the action `grant` argument `tokens` items {ONLY}",
    ),
    "what an argument does not read": (
        whole(TEXT, action=acting({"token": {"type": "string", "items": text()}})),
        f"the action `grant`/0/items {ONLY}",
    ),
    "a refusal": (
        {**artefact({"pull": kind(TEXT)}), "refusals": {"ASK-7": {MARK: True}}},
        f"the contract's refusals/ASK-7 {ONLY}",
    ),
    "an action": (
        whole(TEXT, action={**acting({}), MARK: True}),
        f"grant: carries {MARK}, which this generator does not read",
    ),
}
"""Each place a mark is refused at, and what it is refused with."""


@pytest.mark.parametrize(("described", "said"), MISPLACED.values(), ids=MISPLACED)
def test_a_mark_nothing_generated_could_honour_is_refused_naming_where(described: Schema, said: str) -> None:
    assert said in refusal(described)


@pytest.mark.parametrize("mark", ["true", 1, None, {}])
def test_a_mark_that_is_not_true_or_false_is_refused(mark: object) -> None:
    said = "which is not true or false"
    assert said in refusal(whole(shaped({"token": text(mark=mark)})))
    assert said in refusal(whole(TEXT, action=acting({"token": text(mark=mark)})))
