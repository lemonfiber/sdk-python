# Copyright (c) 2026 NightWorksIO
"""The shapes `/api/actions/plugin-install` and `/api/actions/plugin-update` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


type Signer = SignerVariant1 | SignerVariant2
"""Who a plugin's images are named as signed by: a key or a keyless identity."""


class SignerVariant1(typing.TypedDict):
    """A P-256 public key, as SPKI PEM, checked by its signature alone."""

    pem: str
    """The key, PEM-armoured."""


class SignerVariant2(typing.TypedDict):
    """A Sigstore keyless identity: the OIDC issuer, the certificate subject it issued
    to, and the source repository the certificate names the build as running in.
    """

    issuer: str
    """The OIDC issuer."""
    repository: str
    """The source repository the certificate names, as it writes it."""
    subject: str
    """The subject the certificate names."""


__all__ = [
    "Signer",
    "SignerVariant1",
    "SignerVariant2",
]
