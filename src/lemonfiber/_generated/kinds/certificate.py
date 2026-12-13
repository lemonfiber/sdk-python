# Copyright (c) 2026 NightWorksIO
"""The `certificate` envelope, and the shapes only `certificate` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.pairing import Pairing


class CertificateEnvelope(typing.TypedDict):
    """The envelope carrying `certificate`."""

    api_version: int
    data: CertificateReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["certificate"]


class CertificateReport(typing.TypedDict):
    """What reading or answering a replacement of the certificate came to."""

    browsers: str
    """What replacing it means for a browser reaching a surface over it."""
    compare: typing.NotRequired[str | None]
    """That fingerprint in the short form a person compares with what a phone shows."""
    consequence: str
    """What replacing it means for every phone already paired."""
    device_keys: typing.NotRequired[list[str] | None]
    """The device keys standing, by name: phones that prove the operator, each of which
    is paired again. Nothing where they could not be read.
    """
    fingerprint: typing.NotRequired[str | None]
    """The certificate a phone pins: the new one where it was replaced, the one presented
    now where it was not, and nothing where none is kept or what is kept cannot be
    read. SHA-256 over its DER encoding, in lower-case hex.
    """
    offer: typing.NotRequired[str | None]
    """What answering this reading carries, with the operator password, to replace it.
    Nothing once it was replaced.
    """
    pairing: typing.NotRequired[Pairing | None]
    """The pairing material for the new certificate, which a phone is paired again
    with. Nothing until it was replaced, or where none can be made.
    """
    push_endpoints: typing.NotRequired[list[str] | None]
    """The push endpoints registered, by name, each on a phone that is paired again.
    Nothing where they could not be read.
    """
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """
    replaced: bool
    """Whether it was replaced. Read without an offer, it is not, and what replacing it
    costs is what is said.
    """
    unpaired: typing.NotRequired[str | None]
    """Why no pairing material could be made for the new certificate, where none could."""


__all__ = [
    "CertificateEnvelope",
    "CertificateReport",
]
