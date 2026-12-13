# Copyright (c) 2026 NightWorksIO
"""The `device-key-metadata` envelope, and the shapes only `device-key-metadata` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.instant import Instant


class DeviceKeyMetadataEnvelope(typing.TypedDict):
    """The envelope carrying `device-key-metadata`."""

    api_version: int
    data: DeviceKeyMetadataImported
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["device-key-metadata"]


class DeviceKeyMetadataImported(typing.TypedDict):
    """Authenticator metadata imported, and the device keys the import revoked."""

    imported: Instant
    """When it was imported."""
    next_update: Instant
    """When the file says the next one is published."""
    rehearsed: bool
    """Whether this was a rehearsal: what importing would come to, with nothing kept or
    revoked.
    """
    revoked: list[str]
    """The device keys it revoked, by name, each made by a model it says is revoked or
    compromised.
    """
    serial: int
    """The serial number the file gives itself."""


__all__ = [
    "DeviceKeyMetadataEnvelope",
    "DeviceKeyMetadataImported",
]
