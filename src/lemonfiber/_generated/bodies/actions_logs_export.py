# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/logs-export`, and the shapes only `/api/actions/logs-export` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class LogsExportAction(ActionRequest):
    """The action `logs-export`, with the arguments it is posted with."""

    ACTION = "logs-export"

    forms: list[str] = dataclasses.field(default_factory=lambda: [])
    """The forms to act on."""
    services: list[str] = dataclasses.field(default_factory=lambda: [])
    """The services to act on, leaving the rest of the form alone."""
    tail: int | None = None
    """How many of each service's latest log lines to read, as `GET /api/logs` reads them."""
    severity: str | None = None
    """The least severity a log line declares to be kept: one of the words a log line's
    severity is shown as.
    """
    text: str | None = None
    """Text a log line contains, regardless of case, to be kept."""
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "LogsExportAction",
]
