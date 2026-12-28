# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `BACKUP` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

BACKUP: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "BACKUP-8": ListedRefusal("NOTHING_TO_KEEP", 409, "Raised when a capture finds no file to copy."),
}
"""What the contract says of each `BACKUP` code."""
