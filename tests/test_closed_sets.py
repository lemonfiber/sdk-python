# Copyright (c) 2026 NightWorksIO
"""A word of a closed set the generated contract does not name: read as it came, wherever an answer holds one."""

import json
import pathlib
from typing import TYPE_CHECKING, Final, NamedTuple

import pytest

from lemonfiber import parse_envelope

if TYPE_CHECKING:
    from collections.abc import Iterator

CONTRACT: Final = pathlib.Path(__file__).parent.parent / "contract" / "web-api"
NEWER: Final = "a-word-from-a-newer-stack"
"""A word no closed set of the contract lists."""
FEWEST_SETS: Final = 100
"""The fewest closed sets the contract's examples have ever reached."""

type Json = str | int | float | bool | list[Json] | dict[str, Json] | None
type Schema = dict[str, Json]
type Path = tuple[str | int, ...]


class Place(NamedTuple):
    """One word of a closed set in an answer."""

    of: str
    """The set it is of."""
    path: Path
    """Where it stands."""
    is_key: bool
    """Whether it is the key a variant is held under, rather than a value."""


def read(path: pathlib.Path) -> Schema:
    """Return one document of the contract."""
    return json.loads(path.read_text(encoding="utf-8"))


DEFS: Final = {path.stem: read(path) for path in (CONTRACT / "defs").glob("*.json")}


def under(schema: Schema, key: str) -> Schema:
    """Return the schema or the map of schemas `schema` holds under `key`, or an empty one."""
    held = schema.get(key)
    return held if isinstance(held, dict) else {}


def places(schema: Schema, value: Json, of: str, path: Path) -> Iterator[Place]:
    """Yield each word of a closed set `schema` lists that `value` holds, and what stands under it."""
    reference = schema.get("$ref")
    if isinstance(reference, str):
        name = pathlib.PurePosixPath(reference).stem
        yield from places(DEFS[name], value, name, path)
        return
    listed = schema.get("oneOf") or schema.get("anyOf")
    for variant in listed if isinstance(listed, list) else []:
        if isinstance(variant, dict):
            yield from chosen(variant, value, of, path)
    yield from beneath(schema, value, path)


def chosen(variant: Schema, value: Json, of: str, path: Path) -> Iterator[Place]:
    """Yield the word that says `value` is `variant` where it is, and what stands under it."""
    if "$ref" in variant:
        yield from places(variant, value, of, path)
    elif isinstance(value, str) and variant.get("const") == value:
        yield Place(of, path, is_key=False)
    elif isinstance(value, dict):
        yield from picked(variant, value, of, path)


def beneath(schema: Schema, value: Json, path: Path) -> Iterator[Place]:
    """Yield the places under each property and item `schema` declares of `value`."""
    if isinstance(value, list):
        for at, item in enumerate(value):
            yield from places(under(schema, "items"), item, ".".join((*map(str, path), "[]")), (*path, at))
    elif isinstance(value, dict):
        for key, held in value.items():
            declared = under(under(schema, "properties"), key) or under(schema, "additionalProperties")
            yield from places(declared, held, ".".join(map(str, (*path, key))), (*path, key))


def picked(variant: Schema, value: Schema, of: str, path: Path) -> Iterator[Place]:
    """Yield the word that picks `variant` where it is the one `value` is, and what stands under it."""
    declared = under(variant, "properties")
    tag = next((key for key, held in declared.items() if isinstance(held, dict) and "const" in held), None)
    if tag is not None:
        if value.get(tag) == under(declared, tag)["const"]:
            yield Place(of, (*path, tag), is_key=False)
            yield from places(variant, value, of, path)
    elif len(value) == 1 and (key := next(iter(value))) in declared:
        yield Place(of, (*path, key), is_key=True)
        yield from places(variant, value, of, path)


def renamed(value: Json, path: Path, *, is_key: bool) -> Json:
    """Return `value` with the word at `path` one its set does not list."""
    if not path:
        return NEWER
    step, *rest = path
    if isinstance(value, list):
        return [
            renamed(item, tuple(rest), is_key=is_key) if at == step else item for at, item in enumerate(value)
        ]
    assert isinstance(value, dict)
    if is_key and not rest:
        return {NEWER if key == step else key: held for key, held in value.items()}
    return {
        key: renamed(held, tuple(rest), is_key=is_key) if key == step else held for key, held in value.items()
    }


def in_the_examples() -> dict[str, list[Place]]:
    """Return every place the contract's example answers hold a word of a closed set, by the kind of answer."""
    return {
        path.stem: list(
            places(
                under(under(read(CONTRACT / "kinds" / path.name), "properties"), "data"),
                read(path)["data"],
                path.stem,
                (),
            ),
        )
        for path in sorted((CONTRACT / "examples" / "kinds").glob("*.json"))
    }


FOUND: Final = in_the_examples()


def test_the_examples_hold_enough_closed_sets_to_speak_for_the_rest() -> None:
    assert len({place.of for found in FOUND.values() for place in found}) >= FEWEST_SETS


@pytest.mark.parametrize("kind", [kind for kind, found in FOUND.items() if found])
def test_a_word_the_contract_does_not_name_is_read_as_it_came_with_everything_beside_it(kind: str) -> None:
    answer = read(CONTRACT / "examples" / "kinds" / f"{kind}.json")
    for place in FOUND[kind]:
        newer = {**answer, "data": renamed(answer["data"], place.path, is_key=place.is_key)}
        assert newer != answer
        assert parse_envelope(json.dumps(newer)) == newer, f"{place.of} at {place.path}"
