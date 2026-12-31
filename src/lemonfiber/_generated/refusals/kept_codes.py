# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `KEPT` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

KEPT: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "KEPT-2": ListedRefusal(
        "IN_USE", 409, "Raised when everything kept was to be removed while a service still runs."
    ),
    "KEPT-3": ListedRefusal(
        "JOB_STAYS",
        409,
        "Raised when everything kept was to be removed while a job would not come off this machine.",
    ),
    "KEPT-4": ListedRefusal(
        "USE_UNKNOWN",
        409,
        "Raised when everything kept was to be removed while nothing said whether a service runs.",
    ),
}
"""What the contract says of each `KEPT` code."""
