# Copyright (c) 2026 NightWorksIO
"""The `wake` envelope, and the shapes only `wake` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.instant import Instant


class WakeEnvelope(typing.TypedDict):
    """The envelope carrying `wake`."""

    api_version: int
    data: WakeReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["wake"]


class WakeReport(typing.TypedDict):
    """What one wake was sent to say."""

    id: str
    """The id the wake carried."""
    says: str
    """What it said, in the words every other delivery of the same news carries."""
    sent: Instant
    """When it was sent."""
    title: str
    """What it was titled with."""


__all__ = [
    "WakeEnvelope",
    "WakeReport",
]
