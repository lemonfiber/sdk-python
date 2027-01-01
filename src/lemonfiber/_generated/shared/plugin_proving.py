# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle`, `plugins`, `settings` and `update` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .plugin_constraint import PluginVerdict


class PluginProving(typing.TypedDict):
    """One proof that has to hold before a plugin is reported installed."""

    asks: str
    """What it asks, as the method and the path it is asked at."""
    came_to: typing.NotRequired[PluginVerdict | None]
    """What asking it came to, or nothing where it was not asked.

    Absent on a rehearsal, which asks nothing. That is a different fact from a
    proof that was asked and established nothing, and the two must not read alike:
    one is an account of what would happen, the other is a service that did not
    answer.
    """
    establishes: str
    """What it establishes, in one line."""
    of: typing.NotRequired[str | None]
    """Which of the plugin's services it asks, where the manifest settles that.

    Nothing where it does not, which is a manifest the reader has already refused
    — carried as an absence rather than as a guess, so that a report built from a
    manifest nobody held to the reader says *this was not settled* instead of
    naming whichever service came first.
    """
    proof: str
    """The proof's id, which its verdict is reported against."""
    said: typing.NotRequired[list[str]]
    """The last lines the service it asks wrote, where asking it established nothing; the
    operator's alone, and absent to every other credential.
    """
    why: str
    """Why it is worth asserting."""


__all__ = [
    "PluginProving",
]
