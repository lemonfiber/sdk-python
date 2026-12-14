# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `XSEED` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

XSEED: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "XSEED-1": ListedRefusal(
        "HALTED",
        409,
        "Raised where a cross-seed search was asked while the torrent client refuses the credential the tool holds for it.",
    ),
    "XSEED-2": ListedRefusal(
        "CROSS_DEVICE",
        409,
        "Raised where a cross-seed search was asked while the link directory and a source root are not on one filesystem.",
    ),
}
"""What the contract says of each `XSEED` code."""
