# Copyright (c) 2026 NightWorksIO
"""The shapes `capabilities` and `standing` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


type MemberAct = typing.Literal["play", "ask", "live-tv", "sign-in"]
"""One of a household member's own acts a service the stack runs can stall."""


__all__ = [
    "MemberAct",
]
