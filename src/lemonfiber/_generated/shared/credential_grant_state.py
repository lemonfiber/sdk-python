# Copyright (c) 2026 NightWorksIO
"""The shapes `credentials`, `plugins`, `substitution` and `undo` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .instant import Instant


type CredentialGrantState = typing.Literal["granted", "waiting"]
"""Whether a credential of another service crosses to a third-party plugin."""


CredentialGranted = typing.TypedDict(
    "CredentialGranted",
    {
        "asks": typing.NotRequired[str | None],
        "at": typing.NotRequired[Instant | None],
        "credential": str,
        "for": str,
        "of": str,
        "plugin": str,
        "state": CredentialGrantState,
    },
)
"""A credential of another service granted to a third-party plugin, named by the setting it
is held under and never by its value.
"""


__all__ = [
    "CredentialGrantState",
    "CredentialGranted",
]
