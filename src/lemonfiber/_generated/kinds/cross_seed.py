# Copyright (c) 2026 NightWorksIO
"""The `cross-seed` envelope, and the shapes only `cross-seed` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.credential_taken import CredentialTaken
from ..shared.proof import Proof


type ClientStanding = ClientStandingAccepted | ClientStandingHalted
"""Whether the torrent client takes the cross-seed tool's credential."""


class ClientStandingAccepted(typing.TypedDict):
    """It does."""

    state: typing.Literal["accepted"]


class ClientStandingHalted(typing.TypedDict):
    """It does not, and nothing is added until it does."""

    state: typing.Literal["halted"]
    why: str
    """Why, in the tool's words."""


class CrossSeedEnvelope(typing.TypedDict):
    """The envelope carrying `cross-seed`."""

    api_version: int
    data: CrossSeedReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["cross-seed"]


class CrossSeedIndexer(typing.TypedDict):
    """One indexer a pass asked."""

    answered: IndexerAnswered
    """How it answered."""
    name: str
    """The indexer, as the tool names it."""


type CrossSeedLink = typing.Literal["hardlink", "symlink"]
"""How a link was formed."""


class CrossSeedMatch(typing.TypedDict):
    """One match a pass decided."""

    decision: MatchDecision
    """What was decided."""
    tracker: str
    """The tracker the match is on."""


class CrossSeedPass(typing.TypedDict):
    """The last pass, or the one running."""

    dry_run: bool
    """Whether it was a dry run."""
    ended: typing.NotRequired[int | None]
    """When it ended, in whole Unix seconds, or none while it runs."""
    indexers: list[CrossSeedIndexer]
    """Each indexer it asked."""
    started: int
    """When it started, in whole Unix seconds."""


type CrossSeedState = typing.Literal["unproven", "ready", "searching", "seeding", "degraded", "no-match"]
"""Where cross-seeding stands."""


type IndexerAnswered = IndexerAnsweredAnswered | IndexerAnsweredFailed
"""How one indexer answered a pass."""


class IndexerAnsweredAnswered(typing.TypedDict):
    """It answered every search the pass asked of it."""

    state: typing.Literal["answered"]


class IndexerAnsweredFailed(typing.TypedDict):
    """It failed during the pass, which went on with the others."""

    state: typing.Literal["failed"]
    why: str
    """Why, in the tool's words."""


class IndexerCredential(typing.TypedDict):
    """One indexer's credential."""

    credential: CredentialTaken
    """Whether it is taken."""
    name: str
    """The indexer, as the tool names it."""


type MatchDecision = (
    MatchDecisionAdded
    | MatchDecisionWouldAdd
    | MatchDecisionNearMiss
    | MatchDecisionPartial
    | MatchDecisionSkipped
    | MatchDecisionRefused
)
"""What a pass decided for one match."""


class MatchDecisionAdded(typing.TypedDict):
    """Added to the torrent client, seeding from the files on disk."""

    kind: CrossSeedLink
    """How."""
    link: str
    """The link it formed."""
    state: typing.Literal["added"]


class MatchDecisionNearMiss(typing.TypedDict):
    """The layout differs, as an enclosing folder on one side only does."""

    difference: str
    """The difference, in the tool's words."""
    state: typing.Literal["near-miss"]


class MatchDecisionPartial(typing.TypedDict):
    """Only part of the data matches."""

    missing: list[str]
    """Each piece the household does not hold."""
    state: typing.Literal["partial"]


class MatchDecisionRefused(typing.TypedDict):
    """Refused, because the source and the link are not on one filesystem."""

    link: str
    """Where the link would have formed."""
    source: str
    """The source."""
    state: typing.Literal["refused"]


class MatchDecisionSkipped(typing.TypedDict):
    """Left alone."""

    state: typing.Literal["skipped"]
    why: str
    """The exclusion, or the tracker it already seeds on, in the tool's words."""


class MatchDecisionWouldAdd(typing.TypedDict):
    """What a dry run would add."""

    state: typing.Literal["would-add"]


class MatchedItem(typing.TypedDict):
    """One local item a pass matched, and each match."""

    item: str
    """The item, as the torrent client names it."""
    matches: list[CrossSeedMatch]
    """Each match."""


type Searched = SearchedStarted | SearchedBusy | SearchedUnanswered
"""What asking a cross-seed pass came to."""


class SearchedBusy(typing.TypedDict):
    """A pass was already running, so none started."""

    state: typing.Literal["busy"]


class SearchedStarted(typing.TypedDict):
    """A pass started."""

    state: typing.Literal["started"]


class SearchedUnanswered(typing.TypedDict):
    """The tool did not start one."""

    state: typing.Literal["unanswered"]
    why: str
    """Why, in the tool's words."""


CrossSeedReport = typing.TypedDict(
    "CrossSeedReport",
    {
        "client": ClientStanding,
        "indexers": list[IndexerCredential],
        "items": list[MatchedItem],
        "pass": typing.NotRequired[CrossSeedPass | None],
        "proof": Proof,
        "rehearsed": bool,
        "searched": typing.NotRequired[Searched | None],
        "state": CrossSeedState,
        "tool": str,
    },
)
"""Cross-seeding, and what a cross-seed command did with it."""


__all__ = [
    "ClientStanding",
    "ClientStandingAccepted",
    "ClientStandingHalted",
    "CrossSeedEnvelope",
    "CrossSeedIndexer",
    "CrossSeedLink",
    "CrossSeedMatch",
    "CrossSeedPass",
    "CrossSeedReport",
    "CrossSeedState",
    "IndexerAnswered",
    "IndexerAnsweredAnswered",
    "IndexerAnsweredFailed",
    "IndexerCredential",
    "MatchDecision",
    "MatchDecisionAdded",
    "MatchDecisionNearMiss",
    "MatchDecisionPartial",
    "MatchDecisionRefused",
    "MatchDecisionSkipped",
    "MatchDecisionWouldAdd",
    "MatchedItem",
    "Searched",
    "SearchedBusy",
    "SearchedStarted",
    "SearchedUnanswered",
]
