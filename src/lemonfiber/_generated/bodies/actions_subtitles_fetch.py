# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/subtitles-fetch`, and the shapes only `/api/actions/subtitles-fetch` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest
from ..shared.curator_id import CuratorId


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class SubtitlesFetchAction(ActionRequest):
    """The action `subtitles-fetch`, with the arguments it is posted with."""

    ACTION = "subtitles-fetch"

    media_type: str | None = None
    """The media type a quality choice applies to, or the one item a subtitle fetch is for
    is filed as.
    """
    item_id: CuratorId | None = None
    """The curator's own id for the one item a subtitle fetch is for, as the subtitles read
    lists each item missing a language, filed as the media type beside it; every item
    missing a wanted language where absent.
    """
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "SubtitlesFetchAction",
]
