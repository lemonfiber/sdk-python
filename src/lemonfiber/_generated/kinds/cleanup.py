# Copyright (c) 2026 NightWorksIO
"""The `cleanup` envelope, and the shapes only `cleanup` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.curator_id import CuratorId
from ..shared.episode_numbers import EpisodeNumbers
from ..shared.instant import Instant
from ..shared.media_kind import MediaKind
from ..shared.proof import Proof


type Cleaned = typing.Literal["removed", "kept", "already-gone"]
"""What asking a curator to remove one file came to."""


class CleanedFile(typing.TypedDict):
    """One file an apply asked a curator to remove."""

    came_to: Cleaned
    """What asking came to."""
    curator: str
    """The curator filing it, by its service id."""
    path: str
    """Where it was, as the curator held it."""
    title: str
    """The title it is of, as the curator holds it."""
    why: typing.NotRequired[str | None]
    """Why it was kept; absent where it was not."""


class CleanupApplied(typing.TypedDict):
    """What the last apply came to."""

    at: Instant
    """When it was applied."""
    files: list[CleanedFile]
    """Each file it asked a curator to remove, and what that came to."""
    plan: str
    """The plan applied, by its id."""


class CleanupCandidate(typing.TypedDict):
    """One file a rule chose, with what it holds."""

    episodes: list[EpisodeNumbers]
    """The episodes it holds by their season and number; none for a film."""
    evidence: CleanupEvidence
    """What the household's playback says of it, naming nobody."""
    file: CleanupFile
    """The file."""
    rule: CleanupRule
    """The rule that chose it."""


class CleanupEnvelope(typing.TypedDict):
    """The envelope carrying `cleanup`."""

    api_version: int
    data: CleanupReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["cleanup"]


class CleanupEvidence(typing.TypedDict):
    """What the household's playback says of a candidate, naming nobody."""

    finished: int
    """How many plays of it were finished."""
    last_played: Instant
    """When anybody last played it."""


class CleanupFile(typing.TypedDict):
    """One file a candidate removes."""

    id: CuratorId
    """The curator's id for it."""
    path: str
    """Where it is, as the curator holds it."""
    size: int
    """How large it is, in bytes."""


class CleanupPlan(typing.TypedDict):
    """A cleanup plan: every candidate, by the title it is of, with the space each reclaims,
    the rule that chose it and its evidence.
    """

    drawn: Instant
    """When it was drawn."""
    id: str
    """The SHA-256 of its candidates with each one's files, sizes and evidence, in
    lower-case hexadecimal: what `cleanup-apply` takes.
    """
    reclaims: int
    """How many bytes applying it reclaims."""
    titles: list[CleanupTitle]
    """Each title a candidate is of, whole."""


class CleanupReport(typing.TypedDict):
    """Where library cleanup stands, and what a cleanup command did."""

    applied: typing.NotRequired[CleanupApplied | None]
    """What the last apply came to; absent where nothing was applied yet."""
    idle_days: int
    """How many days without a play keep an item from being a candidate."""
    nothing_matches: bool
    """Whether the plan drawn last matched nothing, so there is nothing to confirm."""
    plan: typing.NotRequired[CleanupPlan | None]
    """The plan last drawn and not yet applied; absent where none is."""
    proof: Proof
    """Whether it is proved against the record of playback, the request service and the
    curators.
    """
    refused: typing.NotRequired[str | None]
    """Why the last plan asked for was refused, where it was."""
    rehearsed: bool
    """Whether this was a rehearsal: a plan drawn is not kept and an apply removes nothing."""
    state: CleanupState
    """Where it stands."""


type CleanupRule = typing.Literal["played-and-idle"]
"""The rule that chose a candidate."""


type CleanupState = typing.Literal[
    "unconfigured", "idle", "dry-run", "awaiting-confirmation", "cleaning", "degraded", "held"
]
"""Where library cleanup stands."""


class CleanupTitle(typing.TypedDict):
    """One title the plan holds candidates of, each answered on its own."""

    candidates: list[CleanupCandidate]
    """Each candidate of it, one file each."""
    curator: str
    """The curator filing it, by its service id."""
    id: CuratorId
    """The curator's id for it."""
    kind: MediaKind
    """The kind of media it is."""
    title: str
    """What it is called, as the curator holds it."""


__all__ = [
    "Cleaned",
    "CleanedFile",
    "CleanupApplied",
    "CleanupCandidate",
    "CleanupEnvelope",
    "CleanupEvidence",
    "CleanupFile",
    "CleanupPlan",
    "CleanupReport",
    "CleanupRule",
    "CleanupState",
    "CleanupTitle",
]
