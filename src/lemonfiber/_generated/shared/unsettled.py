# Copyright (c) 2026 NightWorksIO
"""The shapes `boot`, `lifecycle`, `plugins`, `reset`, `settings`, `substitution`, `undo` and `update` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .remedy import Remedy


class Unsettled(typing.TypedDict):
    """A step that follows an act and did not come through, while the act itself held."""

    remedy: Remedy
    """What to do about it."""
    step: str
    """The step, by what it holds in step with the act."""
    why: str
    """Why it did not come through."""


__all__ = [
    "Unsettled",
]
