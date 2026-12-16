# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/watched-hide`, and the shapes only `/api/actions/watched-hide` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class WatchedHideAction(ActionRequest):
    """The action `watched-hide`, with the arguments it is posted with."""

    ACTION = "watched-hide"

    hidden: bool | None = None
    """Whether a member's own viewing history is to be hidden, or shown again."""
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "WatchedHideAction",
]
