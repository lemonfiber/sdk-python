# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/subtitle-flag`, and the shapes only `/api/actions/subtitle-flag` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class SubtitleFlagAction(ActionRequest):
    """The action `subtitle-flag`, with the arguments it is posted with."""

    ACTION = "subtitle-flag"

    language: str | None = None
    """The language of the subtitle a member flags as wrong, as an ISO 639-1 code."""
    name: str | None = None
    """Who an action addressed to somebody in the household is for, as they sign in."""
    id: str | None = None
    """The thing an action is about, by its id: the title or episode a player's progress
    is on or a subtitle is flagged on, by the identifier the shelf lists it under, the
    title a member asks for, by the identifier their search listed it under, the wake a
    phone confirms, or the cleanup plan the operator applies, by the id drawing it answered.
    """
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "SubtitleFlagAction",
]
