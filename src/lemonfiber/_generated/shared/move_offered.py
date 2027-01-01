# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle` and `update` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .jump import UpdateChange
from .plugin_shape import PluginTaking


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
    "MoveOffered",
    "Unclaimed",
]
