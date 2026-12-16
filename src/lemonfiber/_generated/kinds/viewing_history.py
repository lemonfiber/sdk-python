# Copyright (c) 2026 NightWorksIO
"""The `viewing-history` envelope, and the shapes only `viewing-history` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.episode_numbers import EpisodeNumbers
from ..shared.instant import Instant
from ..shared.medium import Medium


type Completion = CompletionFinished | CompletionPartly | CompletionUnknown
"""How far through a play got."""


class CompletionFinished(typing.TypedDict):
    """Watched to the end, or near enough."""

    state: typing.Literal["finished"]


class CompletionPartly(typing.TypedDict):
    """Part of the way."""

    percent: int
    """How far, in whole percent."""
    state: typing.Literal["partly"]


class CompletionUnknown(typing.TypedDict):
    """The device reported no position, so how far is not known."""

    state: typing.Literal["unknown"]


type HistoryState = typing.Literal["kept", "off", "hidden"]
"""Whether a member's viewing history is answered."""


class ViewingHistoryEnvelope(typing.TypedDict):
    """The envelope carrying `viewing-history`."""

    api_version: int
    data: ViewingHistoryReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["viewing-history"]


class ViewingHistoryReport(typing.TypedDict):
    """A member's own viewing history, as that member reads it."""

    begins: typing.NotRequired[Instant | None]
    """Where the record's history begins; absent where nothing has been recorded."""
    plays: list[WatchedPlay]
    """What they watched, newest first; none while it is off or hidden."""
    rehearsed: bool
    """Whether this was a rehearsal: hiding or showing it changed nothing."""
    state: HistoryState
    """Whether it is kept and answered."""


class WatchedPlay(typing.TypedDict):
    """One thing a member watched."""

    completion: Completion
    """How far through they got."""
    episode: typing.NotRequired[EpisodeNumbers | None]
    """Where an episode falls in its series, where the server says."""
    medium: Medium
    """Which kind of thing it is."""
    series: typing.NotRequired[str | None]
    """The series an episode belongs to, where it is one."""
    title: str
    """What it is called: an episode's own name where it is one."""
    watched: Instant
    """When they started it."""


__all__ = [
    "Completion",
    "CompletionFinished",
    "CompletionPartly",
    "CompletionUnknown",
    "HistoryState",
    "ViewingHistoryEnvelope",
    "ViewingHistoryReport",
    "WatchedPlay",
]
