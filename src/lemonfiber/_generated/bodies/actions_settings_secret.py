# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/settings-secret`, and the shapes only `/api/actions/settings-secret` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class SettingsSecretAction(ActionRequest):
    """The action `settings-secret`, with the arguments it is posted with."""

    ACTION = "settings-secret"

    secret: str | None = None
    """The secret a value is entered for, as the settings read and a service held back
    name it.
    """
    value: str | None = dataclasses.field(default=None, repr=False)
    """What to change the key to, or the value a secret is entered with, written as
    exactly itself and never where it is debugged.
    """
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "SettingsSecretAction",
]
