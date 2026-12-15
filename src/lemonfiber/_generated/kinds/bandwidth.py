# Copyright (c) 2026 NightWorksIO
"""The `bandwidth` envelope, and the shapes only `bandwidth` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.answer import Sharing


class BandwidthEnvelope(typing.TypedDict):
    """The envelope carrying `bandwidth`."""

    api_version: int
    data: Sharing
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["bandwidth"]


__all__ = [
    "BandwidthEnvelope",
]
