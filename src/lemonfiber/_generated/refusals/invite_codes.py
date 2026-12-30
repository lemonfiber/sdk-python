# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `INVITE` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

INVITE: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "INVITE-12": ListedRefusal(
        "SIGNS_IN_ITSELF",
        409,
        "Said where the media server the household watches from holds none of the accounts lemonfiber makes. An invitation there would be an account in another media server, and the address of one the household does not reach.",
    ),
}
"""What the contract says of each `INVITE` code."""
