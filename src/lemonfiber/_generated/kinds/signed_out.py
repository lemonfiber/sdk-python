# Copyright (c) 2026 NightWorksIO
"""The `signed-out` envelope, and the shapes only `signed-out` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class SignedOut(typing.TypedDict):
    """What signing out came to."""

    ended: bool
    """Whether a session this run held was ended."""


class SignedOutEnvelope(typing.TypedDict):
    """The envelope carrying `signed-out`."""

    api_version: int
    data: SignedOut
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["signed-out"]


__all__ = [
    "SignedOut",
    "SignedOutEnvelope",
]
