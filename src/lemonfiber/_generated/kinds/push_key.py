# Copyright (c) 2026 NightWorksIO
"""The `push-key` envelope, and the shapes only `push-key` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class PushKey(typing.TypedDict):
    """The public half of the key pair every wake this stack sends is signed with."""

    public_key: str
    """An uncompressed P-256 point, in base64url, as a browser subscribes with it."""


class PushKeyEnvelope(typing.TypedDict):
    """The envelope carrying `push-key`."""

    api_version: int
    data: PushKey
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["push-key"]


__all__ = [
    "PushKey",
    "PushKeyEnvelope",
]
