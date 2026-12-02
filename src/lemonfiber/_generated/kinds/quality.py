# Copyright (c) 2026 NightWorksIO
"""The `quality` envelope, and the shapes only `quality` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.disposition import Disposition, MusicChoice
from ..shared.proof import Proof
from ..shared.stack_edit import StackEdit


class FormatContribution(typing.TypedDict):
    """One custom format a release matches, and what the profile gives it."""

    format: str
    """The custom format, by name."""
    score: int
    """What the profile gives it; zero where it gives it nothing."""


class PresetChoice(typing.TypedDict):
    """One preset in force, and what it means for the media it applies to — the
    operator's question answered in their own terms, with no scoring vocabulary.
    """

    means: str
    """What it means, in the operator's terms rather than the tool's."""
    needs_transcoding_here: bool
    """Whether this host would have to transcode it in software — the caution
    stated before a choice a household cannot smoothly play.
    """
    preset: str
    """The preset's plain-language name."""
    resolution: str
    """The resolution and encode it targets."""
    scope: str
    """What this applies to: `everything`, or a specific media type."""
    size_per_hour: str
    """Roughly how much disk an hour of it takes."""
    transcoding: str
    """What playback costs, in plain terms."""


type ProfileLimit = typing.Literal["minimum", "cutoff"]
"""Which of a quality profile's two limits a change is to."""


class QualityEnvelope(typing.TypedDict):
    """The envelope carrying `quality`."""

    api_version: int
    data: QualityReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["quality"]


class QualityOffered(typing.TypedDict):
    """What a quality choice may be made from, each in the plain terms the command takes it in."""

    formats: list[str]
    """Every format music may take, least to most demanding."""
    media_types: list[str]
    """Every kind of media a choice may be made for apart from everything at once."""
    presets: list[str]
    """Every resolution preset, least to most demanding."""


class QualityReport(typing.TypedDict):
    """The operator's quality choice, what each preset means, and what the command
    did with it.
    """

    changes: typing.NotRequired[str | None]
    """What a choice changes, in the stack's words; present where this answers one."""
    choices: list[PresetChoice]
    """The global choice first, then each media type set apart from it."""
    customised: bool
    """Whether the quality sync config has been hand-edited since lemonfiber wrote it —
    the `customised` state, in which the preset is no longer authoritative until
    it is deliberately re-asserted. For a reapply, whether an edit was overwritten.
    """
    disposition: Disposition
    """What became of the choice."""
    explained: typing.NotRequired[ScoreExplained | None]
    """A release's score explained, where one was asked about."""
    music: typing.NotRequired[MusicChoice | None]
    """The audio-format choice for music, where one is set — media that has no
    resolution, so it is reported apart from the resolution presets rather than
    forced into their shape.
    """
    offered: QualityOffered
    """What a choice may be made from."""
    overwritten: typing.NotRequired[StackEdit | None]
    """The hand-edited config a reapply replaced — or, rehearsed, would replace — with
    the diff of what goes against what lands in its place.

    Absent everywhere else, and absent for a reapply over a config already in
    lemonfiber's own hand. Consent given against a yes-or-no is consent to
    something the operator was never shown: they know a file they edited is about
    to go, and not which of their lines is in it. The lines are masked the way
    every stack-file diff is, so a key that drifted is named without its value.
    """
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """
    sync: typing.NotRequired[list[QualitySync]]
    """For each curator a quality sync holds to the preset, where the sync stands with it."""


class QualitySync(typing.TypedDict):
    """A quality sync's account of one curator."""

    applied: typing.NotRequired[SyncApplied | None]
    """What a sync asked of lemonfiber did with it; absent where none was asked."""
    curator: str
    """The curator, by name."""
    diff: SyncDiff
    """What reconciling it to the preset would do."""
    differences: list[str]
    """Each way the curator differs from what the catalogue gives the preset, in the
    operator's words.
    """
    media_type: str
    """What it files."""
    proof: Proof
    """Whether the sync is proved."""
    state: SyncState
    """Where the sync stands with it."""


class ScoreExplained(typing.TypedDict):
    """A release's score explained from the curator's own answers."""

    curator: typing.NotRequired[str | None]
    """The curator that scored it; absent where none files that media type."""
    cutoff: typing.NotRequired[int | None]
    """The profile's cutoff score; absent where no profile scores it."""
    formats: list[FormatContribution]
    """Each custom format it matches."""
    media_type: str
    """What it was asked of."""
    minimum: typing.NotRequired[int | None]
    """The profile's minimum score; absent where no profile scores it."""
    profile: typing.NotRequired[str | None]
    """The quality profile that scores it, by name; absent where none does."""
    release: str
    """The release, by its title."""
    standing: ScoreStanding
    """How the total stands against them."""
    total: int
    """What they come to."""
    why: typing.NotRequired[str | None]
    """Why it could not be explained, in the operator's words; absent where it was."""


type ScoreStanding = typing.Literal["below-minimum", "taken", "at-cutoff", "unprofiled", "unknown"]
"""How a release's total stands against the profile it answers."""


type SyncApplied = (
    SyncAppliedWritten | SyncAppliedRehearsed | SyncAppliedUnchanged | SyncAppliedKept | SyncAppliedRefused
)
"""What a sync asked of lemonfiber did with one curator."""


class SyncAppliedKept(typing.TypedDict):
    """A hand edit to the sync's configuration stands, so nothing was written over it."""

    outcome: typing.Literal["kept"]
    path: str
    """The edited configuration, named as it may be shown."""


class SyncAppliedRefused(typing.TypedDict):
    """Nothing was written, or not all of it."""

    outcome: typing.Literal["refused"]
    why: str
    """Why, in the operator's words."""


class SyncAppliedRehearsed(typing.TypedDict):
    """A rehearsal computed the diff and wrote nothing."""

    outcome: typing.Literal["rehearsed"]


class SyncAppliedUnchanged(typing.TypedDict):
    """The curator already holds what the catalogue gives, so nothing was written."""

    outcome: typing.Literal["unchanged"]


class SyncAppliedWritten(typing.TypedDict):
    """The diff was recorded in the journal and the preset written, each removal made;
    the sync takes the preset up when it next runs against the curator.
    """

    outcome: typing.Literal["written"]


class SyncDiff(typing.TypedDict):
    """What reconciling one curator to the preset creates, changes and removes."""

    formats_created: list[str]
    """Each custom format to create, by name."""
    formats_removed: list[str]
    """Each custom format the preset does not name that pruning removes, by name; empty
    while pruning is off.
    """
    limits_changed: typing.NotRequired[list[LimitChange]]
    """Each quality profile's minimum or cutoff score to change."""
    profiles_created: list[str]
    """Each quality profile to create, by name."""
    scores_changed: list[ScoreChange]
    """Each score to change."""


type SyncState = typing.Literal[
    "unconfigured",
    "in-sync",
    "drift",
    "previewed",
    "waiting",
    "failed",
    "unreached",
    "conflict",
    "source-unavailable",
]
"""Where a quality sync stands with one curator."""


LimitChange = typing.TypedDict(
    "LimitChange",
    {
        "from": int,
        "limit": ProfileLimit,
        "profile": str,
        "to": int,
    },
)
"""One quality profile limit a diff changes."""


ScoreChange = typing.TypedDict(
    "ScoreChange",
    {
        "format": str,
        "from": typing.NotRequired[int | None],
        "profile": str,
        "to": int,
    },
)
"""One score a diff changes."""


__all__ = [
    "FormatContribution",
    "LimitChange",
    "PresetChoice",
    "ProfileLimit",
    "QualityEnvelope",
    "QualityOffered",
    "QualityReport",
    "QualitySync",
    "ScoreChange",
    "ScoreExplained",
    "ScoreStanding",
    "SyncApplied",
    "SyncAppliedKept",
    "SyncAppliedRefused",
    "SyncAppliedRehearsed",
    "SyncAppliedUnchanged",
    "SyncAppliedWritten",
    "SyncDiff",
    "SyncState",
]
