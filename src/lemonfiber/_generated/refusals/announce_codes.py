# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `ANNOUNCE` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

ANNOUNCE: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "ANNOUNCE-1": ListedRefusal(
        "NO_LINE", 400, "Raised where a replay named no announce line, or one longer than a line can be."
    ),
    "ANNOUNCE-2": ListedRefusal(
        "NO_SUCH_FILTER", 404, "Raised where a replay named a filter the announce watcher has not loaded."
    ),
}
"""What the contract says of each `ANNOUNCE` code."""
