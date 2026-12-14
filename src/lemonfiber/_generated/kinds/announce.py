# Copyright (c) 2026 NightWorksIO
"""The `announce` envelope, and the shapes only `announce` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.credential_taken import CredentialTaken
from ..shared.proof import Proof


class AnnounceChannel(typing.TypedDict):
    """One announce channel."""

    last_line: typing.NotRequired[int | None]
    """When it last delivered a line, in whole Unix seconds, or none."""
    name: str
    """Its name."""
    network: str
    """The network it is on."""
    state: AnnounceChannelState
    """Whether it is connected."""
    tracker: str
    """The tracker it announces."""


type AnnounceChannelState = typing.Literal["connected", "disconnected"]
"""Whether an announce channel is connected."""


class AnnounceDestination(typing.TypedDict):
    """One download destination's credential."""

    credential: CredentialTaken
    """Whether its credential is taken."""
    name: str
    """The destination, as the watcher names it."""


class AnnounceEnvelope(typing.TypedDict):
    """The envelope carrying `announce`."""

    api_version: int
    data: AnnounceReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["announce"]


class AnnounceReport(typing.TypedDict):
    """Announce-driven grabbing, and what an announce command did with it."""

    channels: list[AnnounceChannel]
    """Each announce channel."""
    destinations: list[AnnounceDestination]
    """Each download destination's credential."""
    filters: list[FilterRead]
    """Each filter, and whether it is silent."""
    held: list[HeldMatch]
    """Each match held."""
    proof: Proof
    """Whether the wiring is proved."""
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done."""
    reloaded: typing.NotRequired[Reloaded | None]
    """What reading the filters again came to; absent where it was not asked."""
    replayed: typing.NotRequired[Replayed | None]
    """The decision a replay came to; absent where none was asked."""
    state: AnnounceState
    """Where it stands."""
    unparsed: int
    """How many lines were recorded unparsed and skipped."""
    watcher: str
    """The watcher, by the service id it runs under."""


type AnnounceState = typing.Literal["unproven", "ready", "watching", "holding", "degraded", "disconnected"]
"""Where announce-driven grabbing stands."""


class AnnounceUncaught(typing.TypedDict):
    """Why one filter did not catch a line."""

    filter: str
    """The filter."""
    why: str
    """Why, in the watcher's words."""


class FilterRead(typing.TypedDict):
    """One filter, as the operator reads it."""

    cap: typing.NotRequired[GrabCap | None]
    """Its cap, or none."""
    capped: bool
    """Whether it holds at its cap."""
    destination: str
    """The destination it delivers to, as the watcher names it."""
    enabled: bool
    """Whether it is enabled."""
    grabs: int
    """The grabs inside the window now."""
    last_matched: typing.NotRequired[int | None]
    """When it last matched, in whole Unix seconds, or none."""
    name: str
    """Its name."""
    silent: bool
    """Whether it is enabled and matched nothing over the silence window."""


class GrabCap(typing.TypedDict):
    """A filter's cap: so many grabs inside a window."""

    grabs: int
    """The grabs allowed inside the window."""
    window: int
    """The window's length, in seconds."""


type HeldBecause = HeldBecauseCapped | HeldBecauseUnanswered
"""Why a match is held."""


class HeldBecauseCapped(typing.TypedDict):
    """Its filter holds at its cap."""

    state: typing.Literal["capped"]


class HeldBecauseUnanswered(typing.TypedDict):
    """Its destination did not answer."""

    destination: str
    """The destination."""
    state: typing.Literal["unanswered"]
    why: str
    """Why, in the watcher's words."""


class HeldMatch(typing.TypedDict):
    """One match held."""

    because: HeldBecause
    """Why it is held."""
    filter: str
    """The filter that matched it."""
    release: str
    """The release."""


type Reloaded = ReloadedLoaded | ReloadedUnanswered
"""What reading an announce watcher's filters again came to."""


class ReloadedLoaded(typing.TypedDict):
    """It read them, loading this many."""

    filters: int
    """How many filters it loaded."""
    state: typing.Literal["loaded"]


class ReloadedUnanswered(typing.TypedDict):
    """It did not read them."""

    state: typing.Literal["unanswered"]
    why: str
    """Why, in the watcher's words."""


type Replayed = (
    ReplayedCaught | ReplayedUncaught | ReplayedUnparsed | ReplayedUnsupported | ReplayedUnanswered
)
"""The decision a replayed announce line came to, nothing grabbed."""


class ReplayedCaught(typing.TypedDict):
    """One filter caught it."""

    filter: str
    """The filter."""
    state: typing.Literal["caught"]


class ReplayedUnanswered(typing.TypedDict):
    """The watcher did not decide it."""

    state: typing.Literal["unanswered"]
    why: str
    """Why, in the watcher's words."""


class ReplayedUncaught(typing.TypedDict):
    """No filter caught it."""

    filters: list[AnnounceUncaught]
    """Why each did not."""
    state: typing.Literal["uncaught"]


class ReplayedUnparsed(typing.TypedDict):
    """The line could not be read."""

    state: typing.Literal["unparsed"]


class ReplayedUnsupported(typing.TypedDict):
    """The watcher cannot decide a line without grabbing it, so none was decided."""

    state: typing.Literal["unsupported"]
    why: str
    """Why, in the watcher's words."""


__all__ = [
    "AnnounceChannel",
    "AnnounceChannelState",
    "AnnounceDestination",
    "AnnounceEnvelope",
    "AnnounceReport",
    "AnnounceState",
    "AnnounceUncaught",
    "FilterRead",
    "GrabCap",
    "HeldBecause",
    "HeldBecauseCapped",
    "HeldBecauseUnanswered",
    "HeldMatch",
    "Reloaded",
    "ReloadedLoaded",
    "ReloadedUnanswered",
    "Replayed",
    "ReplayedCaught",
    "ReplayedUnanswered",
    "ReplayedUncaught",
    "ReplayedUnparsed",
    "ReplayedUnsupported",
]
