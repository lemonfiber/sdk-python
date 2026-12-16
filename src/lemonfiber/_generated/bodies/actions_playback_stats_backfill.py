# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/playback-stats-backfill`, and the shapes only `/api/actions/playback-stats-backfill` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class PlaybackStatsBackfillAction(ActionRequest):
    """The action `playback-stats-backfill`, with the arguments it is posted with."""

    ACTION = "playback-stats-backfill"

    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "PlaybackStatsBackfillAction",
]
