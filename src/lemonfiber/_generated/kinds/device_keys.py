# Copyright (c) 2026 NightWorksIO
"""The `device-keys` envelope, and the shapes only `device-keys` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.device_key_backing import DeviceKeyBacking
from ..shared.instant import Instant


class DeviceKeyListing(typing.TypedDict):
    """Every device key this machine has registered, and what became of a revoke."""

    keys: list[ListedDeviceKey]
    """In the order they were registered."""
    metadata: typing.NotRequired[DeviceKeyMetadata | None]
    """The authenticator metadata kept, left out where none is."""
    rehearsed: bool
    """Whether this was a rehearsal: what revoking would come to, with nothing revoked."""
    revoked: typing.NotRequired[str | None]
    """The device key this request revoked, where it revoked one."""


class DeviceKeyMetadata(typing.TypedDict):
    """The authenticator metadata kept, as the listing names it."""

    imported: Instant
    """When it was imported."""
    next_update: Instant
    """When the file says the next one is published."""
    serial: int
    """The serial number the file gives itself."""


class DeviceKeysEnvelope(typing.TypedDict):
    """The envelope carrying `device-keys`."""

    api_version: int
    data: DeviceKeyListing
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["device-keys"]


class ListedDeviceKey(typing.TypedDict):
    """One device key as the listing shows it."""

    app: str
    """What made it: the app, or the authenticator model as `authenticator:` and its
    AAGUID.
    """
    backing: DeviceKeyBacking
    """Where it lives, as its attestation said."""
    credential: typing.NotRequired[str | None]
    """The credential id a browser asks its authenticator for it by, in base64url, where
    a browser registered it.
    """
    fingerprint: str
    """The SHA-256 of its public half's `SubjectPublicKeyInfo`, in lower-case hex."""
    name: str
    """The name it was registered under."""
    registered: Instant
    """When it was registered."""
    revoked: typing.NotRequired[Instant | None]
    """When it was revoked, where it has been."""
    used: typing.NotRequired[Instant | None]
    """When it last proved a mint, where it has."""


__all__ = [
    "DeviceKeyListing",
    "DeviceKeyMetadata",
    "DeviceKeysEnvelope",
    "ListedDeviceKey",
]
