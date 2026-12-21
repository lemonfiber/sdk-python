# Copyright (c) 2026 NightWorksIO
"""The shapes `credentials`, `plugins`, `substitution` and `undo` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .instant import Instant


type CredentialGrantState = typing.Literal["granted", "waiting"]
"""Whether a credential crosses to a third-party plugin."""


type GrantOwner = typing.Literal["service", "operator"]
"""Whose credential a grant carries, as every surface reads it."""


CredentialGranted = typing.TypedDict(
    "CredentialGranted",
    {
        "asks": typing.NotRequired[str | None],
        "at": typing.NotRequired[Instant | None],
        "credential": str,
        "for": str,
        "of": typing.NotRequired[str | None],
        "owner": GrantOwner,
        "plugin": str,
        "state": CredentialGrantState,
    },
)
"""A credential granted to a third-party plugin, another service's or the operator's own,
named by the setting it is held under and never by its value.
"""


__all__ = [
    "CredentialGrantState",
    "CredentialGranted",
    "GrantOwner",
]
