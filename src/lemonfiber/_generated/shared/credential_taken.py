# Copyright (c) 2026 NightWorksIO
"""The shapes `announce` and `cross-seed` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


type CredentialTaken = CredentialTakenAccepted | CredentialTakenRefused
"""Whether a credential is taken."""


class CredentialTakenAccepted(typing.TypedDict):
    """It is taken."""

    state: typing.Literal["accepted"]


class CredentialTakenRefused(typing.TypedDict):
    """It is refused."""

    state: typing.Literal["refused"]
    why: str
    """Why, in the tool's words."""


__all__ = [
    "CredentialTaken",
    "CredentialTakenAccepted",
    "CredentialTakenRefused",
]
