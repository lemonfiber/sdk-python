# Copyright (c) 2026 NightWorksIO
"""The `playback-stats` envelope, and the shapes only `playback-stats` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.instant import Instant
from ..shared.proof import Proof


class PlaybackBackfill(typing.TypedDict):
    """How far the backfill has come."""

    asked: bool
    """Whether the recorder is asked to look again at its next wake."""
    done: bool
    """Whether it has reached the newest play the server reports."""
    horizon: typing.NotRequired[Instant | None]
    """Where the history kept begins: the oldest play held, or the instant the recorder
    began listening where nothing older was backfilled.
    """
    reached: typing.NotRequired[Instant | None]
    """The start of the newest play the backfill has taken; absent before its first page."""
    reporting: PlaybackReporting
    """Whether the server keeps playback reporting to backfill from."""


class PlaybackDay(typing.TypedDict):
    """One day's totals, naming no member and no title."""

    day: str
    """The day, in UTC, as `YYYY-MM-DD`."""
    plays: int
    """How many plays started on it."""
    seconds: int
    """How many seconds were watched on it."""


type PlaybackReporting = typing.Literal["kept", "not-kept", "unasked"]
"""Whether the media server keeps playback reporting."""


type PlaybackState = typing.Literal[
    "unconfigured", "verifying", "ingesting", "backfilled", "forward-only", "degraded"
]
"""Where playback statistics stand."""


class PlaybackStatsEnvelope(typing.TypedDict):
    """The envelope carrying `playback-stats`."""

    api_version: int
    data: PlaybackStatsReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["playback-stats"]


class PlaybackStatsReport(typing.TypedDict):
    """Whether the record of viewing works, and what a playback-stats command did with it."""

    backfill: PlaybackBackfill
    """How far the backfill from the server's playback reporting has come."""
    days: list[PlaybackDay]
    """Each day kept, oldest first, with its totals, naming no member and no title."""
    hosted: bool
    """Whether this machine runs the recorder."""
    keep_days: int
    """How many days are kept."""
    last_heard: typing.NotRequired[Instant | None]
    """When a session was last heard; absent where none has been."""
    proof: Proof
    """Whether the record is proved against the media server."""
    rehearsed: bool
    """Whether this was a rehearsal: a backfill asked for asks nothing."""
    stale: bool
    """Whether the figures are the last known while the media server does not answer."""
    state: PlaybackState
    """Where it stands."""


__all__ = [
    "PlaybackBackfill",
    "PlaybackDay",
    "PlaybackReporting",
    "PlaybackState",
    "PlaybackStatsEnvelope",
    "PlaybackStatsReport",
]
