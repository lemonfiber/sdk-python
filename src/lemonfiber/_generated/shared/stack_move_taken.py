# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle`, `plugins`, `reset`, `settings`, `substitution` and `update` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


StackMoveTaken = typing.TypedDict(
    "StackMoveTaken",
    {
        "from": typing.NotRequired[str | None],
        "plugin": str,
        "service": str,
        "taken": bool,
        "why": typing.NotRequired[str | None],
    },
)
"""A move in place this run took, or tried to take and could not."""


__all__ = [
    "StackMoveTaken",
]
