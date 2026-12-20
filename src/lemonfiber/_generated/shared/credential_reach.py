# Copyright (c) 2026 NightWorksIO
"""The shapes `config` and `credentials` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


type CredentialReach = CredentialReachUpdated | CredentialReachPending | CredentialReachFailed
"""How far a rotation reached one consumer."""


class CredentialReachFailed(typing.TypedDict):
    """It could not be updated. Named rather than dropped, because a consumer left
    holding the old value is the failure this list exists to surface.
    """

    detail: str
    """Why it could not be."""
    reach: typing.Literal["failed"]


class CredentialReachPending(typing.TypedDict):
    """It will hold the replacement once one more thing happens, and that thing is
    named. A consumer reading the value out of a container's environment has it
    fixed at the moment the container was created, so recording a new one is
    only half of reaching it.
    """

    detail: str
    """What still has to happen, written as the command that does it."""
    reach: typing.Literal["pending"]


class CredentialReachUpdated(typing.TypedDict):
    """It now holds the replacement."""

    reach: typing.Literal["updated"]


class Propagation(typing.TypedDict):
    """One consumer, and how far the rotation reached it."""

    consumer: str
    """What authenticates with the credential."""
    reach: CredentialReach
    """How far the rotation reached it."""


__all__ = [
    "CredentialReach",
    "CredentialReachFailed",
    "CredentialReachPending",
    "CredentialReachUpdated",
    "Propagation",
]
