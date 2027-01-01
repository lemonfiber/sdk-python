# Copyright (c) 2026 NightWorksIO
"""The shapes `plugins` and `status` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .instant import Instant
from .plugin_constraint import PluginVerdict


class PluginMark(typing.TypedDict):
    """What a proof owed a service that did not hold left on it."""

    proofs: typing.NotRequired[list[PluginMarkedProof] | None]
    """Each proof owed it that did not hold, with what asking it came to: at least one.

    The operator's alone, by the per-run token or the operator's session: absent to every
    other credential, which is not that none failed.
    """
    service: str
    """The service it is on."""
    stands: PluginMarkStands
    """Whether it was stopped again, or left running and why."""


type PluginMarkStands = PluginMarkStandsStopped | PluginMarkStandsRunning
"""Where a marked service was left."""


class PluginMarkedProof(typing.TypedDict):
    """One proof a mark names, with what asking it came to."""

    came_to: PluginVerdict
    """What asking it came to."""
    establishes: str
    """What it establishes, in one line."""
    of: str
    """Which of the plugin's services it asks."""
    proof: str
    """The proof's id."""
    said: typing.NotRequired[list[str]]
    """The last lines the service it asks wrote, where asking it established nothing; the
    operator's alone, and absent to every other credential.
    """


class PluginNonconforming(typing.TypedDict):
    """One answer a plugin's adapter gave outside a contract it speaks."""

    at: Instant
    """When it answered so."""
    capability: str
    """The capability it was asked as."""
    operation: str
    """The operation it was asked."""
    plugin: str
    """The plugin whose adapter answered."""
    why: str
    """What was outside the contract."""


PluginMarkStandsRunning = typing.TypedDict(
    "PluginMarkStandsRunning",
    {
        "because": typing.NotRequired[str | None],
        "is": typing.Literal["running"],
    },
)
"""Still running, because it could not be stopped again."""


PluginMarkStandsStopped = typing.TypedDict(
    "PluginMarkStandsStopped",
    {
        "is": typing.Literal["stopped"],
    },
)
"""Stopped again."""


__all__ = [
    "PluginMark",
    "PluginMarkStands",
    "PluginMarkStandsRunning",
    "PluginMarkStandsStopped",
    "PluginMarkedProof",
    "PluginNonconforming",
]
