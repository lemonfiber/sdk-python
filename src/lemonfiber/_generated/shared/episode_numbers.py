# Copyright (c) 2026 NightWorksIO
"""The shapes `cleanup`, `subtitles` and `viewing-history` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class EpisodeNumbers(typing.TypedDict):
    """Where one episode falls in its series."""

    number: int
    """Its number in that season."""
    season: int
    """The season it is in."""


__all__ = [
    "EpisodeNumbers",
]
