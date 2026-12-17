# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `CLEANUP` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

CLEANUP: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "CLEANUP-1": ListedRefusal(
        "NO_WATCH_DATA",
        409,
        "Raised where a cleanup plan was asked while the record of playback cannot be read, its proof is not working, or members' history is off.",
    ),
    "CLEANUP-2": ListedRefusal(
        "PLAN_CHANGED",
        409,
        "Raised where a plan asked to be applied no longer matches what the library holds.",
    ),
    "CLEANUP-3": ListedRefusal(
        "NO_SUCH_PLAN",
        404,
        "Raised where a plan asked to be applied was never drawn or has been applied already.",
    ),
    "CLEANUP-4": ListedRefusal(
        "HELD", 409, "Raised where a plan was asked to be applied while the operator holds cleanup."
    ),
}
"""What the contract says of each `CLEANUP` code."""
