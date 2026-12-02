# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/switch`, and the shapes only `/api/actions/switch` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class SwitchAction(ActionRequest):
    """The action `switch`, with the arguments it is posted with. `approved` and `offer` carry the operator's yes."""

    ACTION = "switch"

    forms: list[str] = dataclasses.field(default_factory=lambda: [])
    """The forms to act on."""
    offer: str | None = None
    """What was read before answering — the offer a repair's yes was read in, the
    listing a restore's was, what a replacement would stop — as it named itself.
    """
    approved: list[str] = dataclasses.field(default_factory=lambda: [])
    """Every value a recipe would carry elsewhere that is approved, as `value@destination`,
    every privileged shape, as `shape@service`, and every credential granted to a
    plugin, as `setting@plugin`, exactly as the reading lists them.
    """
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "SwitchAction",
]
