# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `METRICS` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

METRICS: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "METRICS-1": ListedRefusal(
        "NO_SUCH_DASHBOARD",
        404,
        "Raised where a dashboard was asked for by a name no generated dashboard has.",
    ),
    "METRICS-2": ListedRefusal(
        "NO_SUCH_RANGE",
        400,
        "Raised where a dashboard was asked to be drawn over a range outside what is kept.",
    ),
}
"""What the contract says of each `METRICS` code."""
