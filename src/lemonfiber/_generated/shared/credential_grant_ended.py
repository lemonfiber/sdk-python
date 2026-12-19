# Copyright (c) 2026 NightWorksIO
"""The shapes `plugins`, `substitution` and `undo` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .credential_grant_state import CredentialGranted


class CredentialGrantEnded(typing.TypedDict):
    """A grant that ended, with what the plugin may still hold of it.

    lemonfiber writes the plugin's entries again without the credential, and cannot take
    back a copy the plugin's service already keeps in its own database or configuration;
    replacing the credential is what does.
    """

    grant: CredentialGranted
    """The grant it was."""
    held: bool
    """Whether the plugin may still hold the credential, which it always may."""
    rotate: str
    """The command that replaces the credential, taking back any copy the plugin kept."""


__all__ = [
    "CredentialGrantEnded",
]
