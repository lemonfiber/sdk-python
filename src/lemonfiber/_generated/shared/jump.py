# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle` and `update` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .plugin_shape import PluginTaking


type Jump = typing.Literal["major", "minor", "patch", "untellable"]
"""How large a step from one version to another is.

Named after the part of the version that moved rather than after a size, because
that is the fact an operator weighs: a first-number change is where a project puts
the work that breaks configurations, and the two behind it are where it puts the
work that does not.
"""


class Unclaimed(typing.TypedDict):
    """A part a first start could not claim, stopped again unless `unstopped` names it still
    running.
    """

    adapter: typing.NotRequired[str | None]
    """The service speaking `owner.claim` in front of it, which was asked to claim it; none
    where what is installed or what is held back could not be read to find it.
    """
    service: str
    """The service nobody it trusts holds."""
    why: str
    """Why it is not lemonfiber's: open still, a claim that failed, an adapter that did not
    answer, or what would say so could not be read.
    """


class UpdateChange(typing.TypedDict):
    """What updating one service would change."""

    because: str
    """What the step means, in the words an operator decides on."""
    current: str
    """The version it is standing on now."""
    irreversible: bool
    """Whether taking it is a step nothing walks back."""
    jump: Jump
    """How large the step between them is."""
    refused: bool
    """Whether lemonfiber refuses to take it at all."""
    service: str
    """The service, by its manifest id, which is also its Compose service name."""
    target: str
    """The version this build pins for it."""


MoveOffered = typing.TypedDict(
    "MoveOffered",
    {
        "approvals": typing.NotRequired[list[str]],
        "changes": typing.NotRequired[list[UpdateChange]],
        "configured_by": typing.NotRequired[str | None],
        "from": typing.NotRequired[str | None],
        "interrupts": typing.NotRequired[list[str]],
        "plugin": str,
        "service": str,
        "shipped_in": typing.NotRequired[str | None],
        "taking": typing.NotRequired[list[PluginTaking]],
        "withdrawn": typing.NotRequired[str | None],
    },
)
"""What an update of the stack brings to the copy this build pins: a part taking the place
of the stack's own service of its id, or, where [`Self::from`] says so, a plugin
installed at another copy.
"""


__all__ = [
    "Jump",
    "MoveOffered",
    "Unclaimed",
    "UpdateChange",
]
