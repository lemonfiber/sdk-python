# Copyright (c) 2026 NightWorksIO
"""The shapes `announce`, `automations`, `cleanup`, `cross-seed`, `metrics`, `playback-stats`, `quality` and `subtitles` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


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


__all__ = [
    "Proof",
    "ProofState",
]
