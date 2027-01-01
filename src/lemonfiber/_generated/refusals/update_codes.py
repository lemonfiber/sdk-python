# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `UPDATE` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

UPDATE: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "UPDATE-2": ListedRefusal(
        "NO_SUCH_SERVICE",
        404,
        "Raised when the service an update was narrowed to is not one the stack declares.",
    ),
    "UPDATE-3": ListedRefusal(
        "STILL_TRANSFERRING",
        409,
        "Raised when transfers are still in flight and the run was told neither to wait nor to interrupt them.",
    ),
    "UPDATE-4": ListedRefusal(
        "CAPTURE_LEFT_IT_DOWN",
        500,
        "Raised when the stack came down for a backup that was not made, and something of it would not start again.",
    ),
    "UPDATE-5": ListedRefusal(
        "UPDATE_MOVED",
        400,
        "Raised where an update names an offer that is not the one a fresh look at the releases builds.",
    ),
    "UPDATE-6": ListedRefusal(
        "BACKUP_NOT_MADE",
        500,
        "Raised when the stack came down for a backup that was not made, and runs again.",
    ),
    "UPDATE-7": ListedRefusal(
        "CUT_OFF", 500, "Raised when an update of a plugin that was cut off could not be put back."
    ),
}
"""What the contract says of each `UPDATE` code."""
