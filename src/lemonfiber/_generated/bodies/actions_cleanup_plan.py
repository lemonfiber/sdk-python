# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/cleanup-plan`, and the shapes only `/api/actions/cleanup-plan` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class CleanupPlanAction(ActionRequest):
    """The action `cleanup-plan`, with the arguments it is posted with."""

    ACTION = "cleanup-plan"

    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "CleanupPlanAction",
]
