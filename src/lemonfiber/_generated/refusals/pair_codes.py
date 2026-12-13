# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `PAIR` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

PAIR: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "PAIR-6": ListedRefusal(
        "CERTIFICATE_MOVED",
        400,
        "Raised when the certificate phones pin changed since its replacement was read.",
    ),
}
"""What the contract says of each `PAIR` code."""
