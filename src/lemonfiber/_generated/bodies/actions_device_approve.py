# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/device-approve`, and the shapes only `/api/actions/device-approve` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class DeviceApproveAction(ActionRequest):
    """The action `device-approve`, with the arguments it is posted with."""

    ACTION = "device-approve"

    code: str | None = dataclasses.field(default=None, repr=False)
    """The code another device's own app shows, which a member approves for their own
    account.
    """
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "DeviceApproveAction",
]
