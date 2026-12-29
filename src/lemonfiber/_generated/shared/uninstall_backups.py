# Copyright (c) 2026 NightWorksIO
"""The shapes `stored` and `uninstall` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .instant import Instant


class UninstallBackups(typing.TypedDict):
    """The directory the backups lie in, which a removal leaves with everything in it."""

    alone: bool
    """Whether they were all that was left of what lemonfiber keeps on this machine when
    this was read.
    """
    archives: int
    """How many archives it holds."""
    at: str
    """Where it is."""
    by_hand: str
    """How to remove the directory for good, by hand."""
    bytes: int
    """What everything in it occupies."""
    marked: list[UninstallMarked]
    """Each archive a new install leaves when it prunes its own, by name."""
    newest: typing.NotRequired[str | None]
    """The archive made last, where there is one: what a new install is given back from."""
    newest_made: typing.NotRequired[Instant | None]
    """When that one was made."""


class UninstallMarked(typing.TypedDict):
    """An archive a new install leaves when it prunes its own."""

    made: Instant
    """When it was made."""
    name: str
    """What it is called."""


__all__ = [
    "UninstallBackups",
    "UninstallMarked",
]
