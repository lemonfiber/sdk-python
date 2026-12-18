# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/metrics-regenerate`, and the shapes only `/api/actions/metrics-regenerate` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class MetricsRegenerateAction(ActionRequest):
    """The action `metrics-regenerate`, with the arguments it is posted with."""

    ACTION = "metrics-regenerate"

    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "MetricsRegenerateAction",
]
