# Copyright (c) 2026 NightWorksIO
"""The `pairing` envelope, and the shapes only `pairing` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.pairing import Pairing


class PairingEnvelope(typing.TypedDict):
    """The envelope carrying `pairing`."""

    api_version: int
    data: Pairing
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["pairing"]


__all__ = [
    "PairingEnvelope",
]
