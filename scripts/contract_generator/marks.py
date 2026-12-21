# Copyright (c) 2026 NightWorksIO
"""The mark a property or an action's argument carries where its value is a secret, read, and refused anywhere else."""

import json
from typing import TYPE_CHECKING

from scripts.contract_generator.artefact import MARK, array_of, object_of
from scripts.contract_generator.refused import refuse

if TYPE_CHECKING:
    from collections.abc import Container, Iterator, Mapping

READ_AS_WRITTEN = frozenset({"kinds", "actions"})
"""The parts of the artefact whose marks are read as each schema is written."""

BODIES = "bodies"
"""The request bodies of the doors that are no action, which nothing is generated from: a mark there is passed over."""


def misplaced(origin: str) -> str:
    """Return what a mark is refused with where nothing generated from it could honour it."""
    return f"{origin} is marked {MARK}, which only a kind's property or an action's argument may be"


def marked(node: object, path: str) -> Iterator[tuple[str, dict[str, object]]]:
    """Yield every schema in `node` carrying the mark, whatever its value, with where it sits."""
    items = array_of(node)
    if items is not None:
        for at, item in enumerate(items):
            yield from marked(item, f"{path}/{at}")
        return
    named = object_of(node)
    if named is None:
        return
    if MARK in named:
        yield path, named
    for key, value in named.items():
        yield from marked(value, f"{path}/{key}")


def unmarked(schema: object, origin: str) -> tuple[object, bool]:
    """Return a property's or an argument's schema without its mark, and whether the mark is there as true."""
    node = object_of(schema)
    if node is None or MARK not in node:
        return schema, False
    mark = node[MARK]
    if not isinstance(mark, bool):
        refuse(f"{origin} is marked {MARK} {json.dumps(mark)}, which is not true or false")
    return {key: value for key, value in node.items() if key != MARK}, mark


def every_mark_read(schema: object, origin: str, read: Container[int]) -> None:
    """Refuse a schema carrying a mark none of the generated code was written from, `read` holding each one that was."""
    for path, node in marked(schema, origin):
        if id(node) not in read:
            refuse(misplaced(path))


def no_mark_beside_the_schemas(artefact: Mapping[str, object]) -> None:
    """Refuse a mark in a part of the artefact that describes no kind, action or body."""
    for part, held in artefact.items():
        if part not in READ_AS_WRITTEN and part != BODIES:
            every_mark_read(held, f"the contract's {part}", frozenset[int]())
