# Copyright (c) 2026 NightWorksIO
"""The shapes `administrator-reset` and `invitation` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class ResetSignedOut(typing.TypedDict):
    """What a reset came to at one place somebody was signed in."""

    how: SignedOutHow
    """Whether they are signed out there."""
    place: SignedOutOf
    """Where."""
    said: str
    """The same in words every surface can show."""


type SignedOutHow = typing.Literal["signed-out", "still-signed-in", "not-known"]
"""Whether a reset signed somebody out of one place."""


type SignedOutOf = typing.Literal["media-server", "lemonfiber", "request-service"]
"""A place a reset signs somebody out of."""


__all__ = [
    "ResetSignedOut",
    "SignedOutHow",
    "SignedOutOf",
]
