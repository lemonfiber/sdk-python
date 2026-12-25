# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle`, `settings` and `update` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class Unchecked(typing.TypedDict):
    """A part lemonfiber's record says it holds that a start could not check, left running:
    its adapter could not be asked, did not answer, or did not say for certain who holds it
    within the start's patience.
    """

    adapter: str
    """The service speaking `owner.claim` in front of it, which was asked who holds it."""
    service: str
    """The service left running."""
    why: str
    """Why who holds it could not be checked."""


class Unstopped(typing.TypedDict):
    """A service an act started that a proof owed it did not hold for, left running because it
    could not be stopped again.
    """

    because: str
    """Why it could not be stopped."""
    service: str
    """The service."""


__all__ = [
    "Unchecked",
    "Unstopped",
]
