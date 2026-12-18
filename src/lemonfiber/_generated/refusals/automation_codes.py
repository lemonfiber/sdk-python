# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `AUTOMATION` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

AUTOMATION: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "AUTOMATION-1": ListedRefusal(
        "NOT_RUN", 404, "Raised where an automation the stack does not run was asked about or asked to act."
    ),
    "AUTOMATION-2": ListedRefusal(
        "QUERY_REFUSED",
        401,
        "Raised when a metrics query arrives without the key the core minted for the renderer.",
    ),
}
"""What the contract says of each `AUTOMATION` code."""
