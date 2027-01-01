# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `UNDO` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

UNDO: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "UNDO-5": ListedRefusal(
        "MOVED_FOR_GOOD",
        409,
        "Raised when a run moved one of lemonfiber's own guards onto its plugin, which no undo or removal puts back.",
    ),
    "UNDO-6": ListedRefusal(
        "DELETES_FILES", 409, "Raised when putting a run back deletes files and nobody said yes to that."
    ),
    "UNDO-7": ListedRefusal(
        "DELETION_MOVED",
        400,
        "Raised when the yes to the files an undo deletes was given for what has since changed.",
    ),
}
"""What the contract says of each `UNDO` code."""
