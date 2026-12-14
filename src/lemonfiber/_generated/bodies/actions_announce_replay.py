# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/announce-replay`, and the shapes only `/api/actions/announce-replay` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class AnnounceReplayAction(ActionRequest):
    """The action `announce-replay`, with the arguments it is posted with."""

    ACTION = "announce-replay"

    line: str | None = None
    """What the household's line carries, as `<down>/<up>`, where the operator knows; or the
    announce line a replay decides, as the channel delivered it.
    """
    tracker: str | None = None
    """The tracker an announce line was announced on."""
    filter: str | None = None
    """The one filter an announce line is held against, or every filter where absent."""
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "AnnounceReplayAction",
]
