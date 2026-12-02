# Copyright (c) 2026 NightWorksIO
"""The `quality` envelope, and the shapes only `quality` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.disposition import Disposition, MusicChoice
from ..shared.stack_edit import StackEdit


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


class Proof(typing.TypedDict):
    """Whether an automation works, in the one shape every automation's read carries it."""

    against: str
    """What it ran against, named."""
    checked: typing.NotRequired[int | None]
    """When it last ran, in whole Unix seconds; absent where it never has."""
    state: ProofState
    """What the proof came to."""
    why: typing.NotRequired[str | None]
    """Why it is not working, in the operator's words; absent where it is."""


type ProofState = typing.Literal["working", "unproven", "unknown"]
"""What a proof came to."""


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


class SyncDiff(typing.TypedDict):
    """What reconciling one curator to the preset creates, changes and removes."""

    formats_created: list[str]
    """Each custom format to create, by name."""
    formats_removed: list[str]
    """Each custom format the preset does not name that pruning removes, by name; empty
    while pruning is off.
    """
    profiles_created: list[str]
    """Each quality profile to create, by name."""
    scores_changed: list[ScoreChange]
    """Each score to change."""


type SyncState = typing.Literal[
    "unconfigured", "in-sync", "drift", "previewed", "waiting", "failed", "conflict", "source-unavailable"
]
"""Where a quality sync stands with one curator."""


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
    "PresetChoice",
    "Proof",
    "ProofState",
    "QualityEnvelope",
    "QualityOffered",
    "QualityReport",
    "QualitySync",
    "ScoreChange",
    "SyncDiff",
    "SyncState",
]
