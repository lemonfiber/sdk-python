# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/companion-certificate`, and the shapes only `/api/actions/companion-certificate` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class CompanionCertificateAction(ActionRequest):
    """The action `companion-certificate`, with the arguments it is posted with. `offer` carries the operator's yes."""

    ACTION = "companion-certificate"

    password: str | None = dataclasses.field(default=None, repr=False)
    """The operator password, given again with a yes that asks for it."""
    offer: str | None = None
    """What was read before answering — the offer a repair's yes was read in, the
    listing a restore's was, what a replacement would stop — as it named itself.
    """
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "CompanionCertificateAction",
]
