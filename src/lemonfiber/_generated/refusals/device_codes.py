# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `DEVICE` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

DEVICE: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "DEVICE-1": ListedRefusal(
        "NOT_A_DEVICE_NAME", 400, "Raised when a device key is asked for under a word that cannot name one."
    ),
    "DEVICE-10": ListedRefusal(
        "CHALLENGE_NOT_STANDING", 403, "Raised when a mint carries a challenge that does not stand."
    ),
    "DEVICE-11": ListedRefusal(
        "SIGNATURE_WRONG", 401, "Raised when a mint's signature does not verify against the device key."
    ),
    "DEVICE-12": ListedRefusal(
        "NO_CHALLENGE", 500, "Raised when this machine would not supply the bytes a challenge is made of."
    ),
    "DEVICE-13": ListedRefusal(
        "ATTESTATION_REVOKED",
        403,
        "Raised when an attestation's chain carries a certificate Google lists as revoked or suspended.",
    ),
    "DEVICE-14": ListedRefusal(
        "NO_BROWSER_ATTESTATION",
        400,
        "Raised when a browser's registration carries no attestation, or one the authenticator made of itself.",
    ),
    "DEVICE-15": ListedRefusal(
        "BROWSER_ATTESTATION_UNVERIFIED",
        400,
        "Raised when a browser's attestation does not verify, or chains to no root the imported metadata lists for its model.",
    ),
    "DEVICE-16": ListedRefusal(
        "NO_METADATA", 409, "Raised when a browser registers a key and no authenticator metadata is imported."
    ),
    "DEVICE-17": ListedRefusal(
        "MODEL_UNLISTED",
        403,
        "Raised when the imported metadata does not list a browser's authenticator model.",
    ),
    "DEVICE-18": ListedRefusal(
        "NO_ATTACHMENT", 403, "Raised when the imported metadata gives a model neither attachment hint."
    ),
    "DEVICE-19": ListedRefusal(
        "MODEL_COMPROMISED",
        403,
        "Raised when the imported metadata gives a model a compromised latest status.",
    ),
    "DEVICE-2": ListedRefusal(
        "DEVICE_NAME_TAKEN",
        409,
        "Raised when a device key is registered under a name another device key holds.",
    ),
    "DEVICE-20": ListedRefusal(
        "SYNCED_PASSKEY", 400, "Raised when a browser's key is a passkey that may sync to other devices."
    ),
    "DEVICE-21": ListedRefusal(
        "USER_NOT_VERIFIED", 400, "Raised when a browser's authenticator did not verify the user."
    ),
    "DEVICE-22": ListedRefusal(
        "NOT_THE_CONSOLE", 400, "Raised when a browser's registration or assertion was made for another site."
    ),
    "DEVICE-23": ListedRefusal(
        "UNTRUSTED_MODEL", 403, "Raised when a browser's authenticator model is not on the trusted list."
    ),
    "DEVICE-24": ListedRefusal("NOT_ES256", 400, "Raised when a browser's key is not an ES256 P-256 key."),
    "DEVICE-25": ListedRefusal(
        "NOT_METADATA",
        400,
        "Raised when a file imported as authenticator metadata is not a signed metadata file.",
    ),
    "DEVICE-26": ListedRefusal(
        "METADATA_UNVERIFIED", 400, "Raised when authenticator metadata's signature or chain does not verify."
    ),
    "DEVICE-27": ListedRefusal(
        "METADATA_DATED", 400, "Raised when authenticator metadata's chain is outside its dates."
    ),
    "DEVICE-28": ListedRefusal(
        "METADATA_OLDER", 409, "Raised when authenticator metadata is older than the file kept."
    ),
    "DEVICE-29": ListedRefusal(
        "COUNT_DID_NOT_RISE", 401, "Raised when a browser's assertion carries a sign count that did not rise."
    ),
    "DEVICE-3": ListedRefusal(
        "PUBLIC_HALF_TAKEN",
        409,
        "Raised when a device key is registered with a public half another device key holds.",
    ),
    "DEVICE-4": ListedRefusal("NOT_P256", 400, "Raised when the public half given is not a P-256 key."),
    "DEVICE-5": ListedRefusal(
        "NO_ATTESTATION", 400, "Raised when a device key is registered with no attestation."
    ),
    "DEVICE-6": ListedRefusal(
        "ATTESTATION_UNVERIFIED",
        400,
        "Raised when an attestation does not verify, or does not cover the public half.",
    ),
    "DEVICE-7": ListedRefusal(
        "IN_SOFTWARE",
        400,
        "Raised when an attestation places the key in software, or says it was not made in the hardware that keeps it.",
    ),
    "DEVICE-8": ListedRefusal(
        "UNTRUSTED_APP", 403, "Raised when an attestation names an app this stack does not trust."
    ),
    "DEVICE-9": ListedRefusal(
        "NOT_REGISTERED", 404, "Raised when a device key named is not registered, or was revoked."
    ),
}
"""What the contract says of each `DEVICE` code."""
