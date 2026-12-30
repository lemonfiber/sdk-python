# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle`, `reset`, `seed`, `settings`, `update` and `watch` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class Unstopped(typing.TypedDict):
    """A service an act started that a proof owed it did not hold for, left running because it
    could not be stopped again.
    """

    because: str
    """Why it could not be stopped."""
    service: str
    """The service."""


__all__ = [
    "Unstopped",
]
