# Copyright (c) 2026 NightWorksIO
"""The `standing` envelope, and the shapes only `standing` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.member_act import MemberAct


type PlayOrigin = str
"""The origin a browser plays a title from, as a content security policy names it:
its scheme, host and port alone.
"""


class StackStanding(typing.TypedDict):
    """What the web API composes its routes and its answers from."""

    members_mint: bool
    """Whether household members may mint keys for themselves."""
    plays_from: typing.NotRequired[PlayOrigin | None]
    """The origin a browser plays a title from, which the page's policy allows, where
    the core knows one: built from the stack's front door, never from a request.
    """
    reaches: list[str]
    """Each operation a command asks that its contract gained after its first minor and
    the service asked for it declares, as `capability@major/operation`.
    """
    stack: typing.NotRequired[str | None]
    """The stack's own identifier, the one pairing material carries; absent where this
    machine has nowhere to keep one.
    """
    stalled: list[MemberAct]
    """Each of a household member's own acts a service carrying a mark stalls, by the core
    capability it fills, until the mark is cleared.
    """
    switched_off: list[str]
    """Each setting that is off on this machine and without which a command is refused or
    a household member's browser is not woken.
    """
    told: bool
    """Whether a way to be told is configured."""
    unready: typing.NotRequired[list[Unready]]
    """Each action this machine is not set up for, and why: read where the standing is
    asked for with it, and empty otherwise.
    """
    waiting: bool
    """Whether a phone's push endpoint is waiting to be woken."""


class StandingEnvelope(typing.TypedDict):
    """The envelope carrying `standing`."""

    api_version: int
    data: StackStanding
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["standing"]


class Unready(typing.TypedDict):
    """An action this machine is not set up for."""

    action: Unserved
    """Which it is."""
    said: str
    """Why, as the operator is told it."""


type Unserved = typing.Literal["play", "invite"]
"""An action a surface offers only where the machine is set up for it."""


__all__ = [
    "PlayOrigin",
    "StackStanding",
    "StandingEnvelope",
    "Unready",
    "Unserved",
]
