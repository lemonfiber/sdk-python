# Copyright (c) 2026 NightWorksIO
"""The `subtitles` envelope, and the shapes only `subtitles` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.instant import Instant
from ..shared.proof import Proof


class EpisodeNumbers(typing.TypedDict):
    """Where one episode falls in its series."""

    number: int
    """Its number in that season."""
    season: int
    """The season it is in."""


type FetchOutcome = FetchOutcomeFetched | FetchOutcomeRehearsed | FetchOutcomeUnanswered
"""What a fetch came to."""


class FetchOutcomeFetched(typing.TypedDict):
    """The finder fetched."""

    placed: list[SubtitlePlacement]
    """Each subtitle placed."""
    state: typing.Literal["fetched"]
    unfound: list[UnfoundSubtitle]
    """Each wanted language none was found in."""


class FetchOutcomeRehearsed(typing.TypedDict):
    """A rehearsal: the fetch a real run would ask for."""

    state: typing.Literal["rehearsed"]


class FetchOutcomeUnanswered(typing.TypedDict):
    """The finder did not fetch."""

    state: typing.Literal["unanswered"]
    why: str
    """Why, in the finder's words."""


class ItemFetched(typing.TypedDict):
    """What a fetch for one item came to."""

    item: SubtitledItem
    """The item."""
    outcome: FetchOutcome
    """What the fetch came to."""


type MediaKind = typing.Literal["tv", "movies"]
"""The two kinds of video a household files by resolution."""


class MissingSubtitles(typing.TypedDict):
    """One tracked item that lacks a wanted language."""

    item: SubtitledItem
    """The item."""
    languages: list[str]
    """Each wanted language it lacks, as ISO 639-1 codes."""


class SubtitlePlacement(typing.TypedDict):
    """One subtitle a finder placed."""

    file: str
    """The file beside the media it was placed in."""
    language: str
    """Its language, as an ISO 639-1 code."""
    provider: str
    """The provider it came from."""


class SubtitleProviderRead(typing.TypedDict):
    """One provider a subtitle finder offers, and whether it is in use."""

    account: bool
    """Whether it needs an account."""
    in_use: bool
    """Whether the finder uses it."""
    name: str
    """Its name, as the finder names it."""
    paid: bool
    """Whether it needs a paid tier."""
    state: SubtitleProviderState
    """Where it stands."""


type SubtitleProviderState = (
    typing.Literal["working", "off"]
    | SubtitleProviderStateVariant2
    | SubtitleProviderStateVariant3
    | SubtitleProviderStateVariant4
)
"""Where a provider a subtitle finder offers stands."""


class SubtitleProviderStateVariant2RateLimited(typing.TypedDict):
    until: Instant
    """When it may be asked again."""


class SubtitleProviderStateVariant3(typing.TypedDict):
    """It cannot be reached."""

    unavailable: SubtitleProviderStateVariant3Unavailable


class SubtitleProviderStateVariant3Unavailable(typing.TypedDict):
    why: str
    """Why, in the finder's words."""


class SubtitleProviderStateVariant4(typing.TypedDict):
    """It does not take the credential the finder holds for it."""

    refused: SubtitleProviderStateVariant4Refused


class SubtitleProviderStateVariant4Refused(typing.TypedDict):
    why: str
    """Why, in the finder's words."""


class SubtitledItem(typing.TypedDict):
    """One title a curator files, named by the kind it files it as and the curator's own id
    for it, and from minor 2 one episode of it by its season and number.
    """

    episode: typing.NotRequired[EpisodeNumbers | None]
    """The one episode of it meant, from minor 2; none for the whole title."""
    id: int
    """The curator's own id for it."""
    which: MediaKind
    """The kind of video it is filed as."""


class SubtitlesEnvelope(typing.TypedDict):
    """The envelope carrying `subtitles`."""

    api_version: int
    data: SubtitlesReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["subtitles"]


class SubtitlesReport(typing.TypedDict):
    """The subtitle finder, and what a subtitles command did with it."""

    fetched: typing.NotRequired[list[ItemFetched]]
    """What each fetch asked for came to; empty where none was asked."""
    finder: typing.NotRequired[str | None]
    """The finder, by the service id it runs under; absent where the stack has none."""
    languages: list[str]
    """The household's language profile: each wanted language as an ISO 639-1 code, most
    wanted first; empty where it is unset.
    """
    missing: list[MissingSubtitles]
    """Each item the finder tracks that lacks a wanted language."""
    proof: Proof
    """Whether the wiring is proved."""
    providers: list[SubtitleProviderRead]
    """Each provider the finder offers."""
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done."""
    state: SubtitlesState
    """Where the finder stands."""


type SubtitlesState = typing.Literal[
    "unconfigured", "no-profile", "unproven", "ready", "fetching", "complete", "degraded"
]
"""Where a subtitle finder stands."""


class UnfoundSubtitle(typing.TypedDict):
    """A wanted language a fetch found no subtitle in."""

    language: str
    """The language, as an ISO 639-1 code."""
    why: str
    """Why none was placed, in the finder's words."""


SubtitleProviderStateVariant2 = typing.TypedDict(
    "SubtitleProviderStateVariant2",
    {
        "rate-limited": SubtitleProviderStateVariant2RateLimited,
    },
)
"""It turned the finder away for asking too often."""


__all__ = [
    "EpisodeNumbers",
    "FetchOutcome",
    "FetchOutcomeFetched",
    "FetchOutcomeRehearsed",
    "FetchOutcomeUnanswered",
    "ItemFetched",
    "MediaKind",
    "MissingSubtitles",
    "SubtitlePlacement",
    "SubtitleProviderRead",
    "SubtitleProviderState",
    "SubtitleProviderStateVariant2",
    "SubtitleProviderStateVariant2RateLimited",
    "SubtitleProviderStateVariant3",
    "SubtitleProviderStateVariant3Unavailable",
    "SubtitleProviderStateVariant4",
    "SubtitleProviderStateVariant4Refused",
    "SubtitledItem",
    "SubtitlesEnvelope",
    "SubtitlesReport",
    "SubtitlesState",
    "UnfoundSubtitle",
]
