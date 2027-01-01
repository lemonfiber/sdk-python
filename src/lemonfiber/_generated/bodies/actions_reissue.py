# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/reissue`, and the shapes only `/api/actions/reissue` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class ReissueAction(ActionRequest):
    """The action `reissue`, with the arguments it is posted with. `confirm` carries the operator's yes."""

    ACTION = "reissue"

    name: str | None = None
    """Who an action addressed to somebody in the household is for, as they sign in."""
    with_code: bool = False
    """Whether a one-time code is given beside the personal link, for a device nobody can
    type a password on.
    """
    lost: bool = False
    """Whether a device of theirs is lost, so the request service is asked to sign everybody
    out too. Unconfirmed, what that comes to is said and nothing is done.
    """
    confirm: bool = False
    """Whether a cost the action would incur was agreed to in advance."""
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "ReissueAction",
]
