# Copyright (c) 2026 NightWorksIO
"""The shapes `dashboard`, `household` and `removal` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


type TakenOut = typing.Literal["deleted", "kept", "not-known"]
"""What taking somebody out of the household does to their account where it is held."""


__all__ = [
    "TakenOut",
]
