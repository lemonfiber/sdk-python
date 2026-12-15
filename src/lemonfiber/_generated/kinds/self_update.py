# Copyright (c) 2026 NightWorksIO
"""The `self-update` envelope, and the shapes only `self-update` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.installed import UpdateReport


class SelfUpdateEnvelope(typing.TypedDict):
    """The envelope carrying `self-update`."""

    api_version: int
    data: UpdateReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["self-update"]


__all__ = [
    "SelfUpdateEnvelope",
]
