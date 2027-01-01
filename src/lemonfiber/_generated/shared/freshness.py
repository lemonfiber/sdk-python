# Copyright (c) 2026 NightWorksIO
"""The shapes `space`, `status` and `update` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .instant import Instant


type Freshness = FreshnessLive | FreshnessAsOf
"""How much a reading can be relied on."""


type Level = typing.Literal["unknown", "ample", "advisory", "warning", "critical", "exhausted"]
"""Where a volume stands."""


type Role = typing.Literal["data", "services", "images"]
"""Which of the two volumes a reading is about."""


class Volume(typing.TypedDict):
    """One volume, as one run measured it."""

    at: str
    """The path that was measured."""
    committed: int
    """The bytes already committed to landing here."""
    free: typing.NotRequired[int | None]
    """Bytes free, or nothing where the volume could not be read."""
    level: Level
    """Where it stands."""
    limit: typing.NotRequired[int | None]
    """The effective limit — the mount's own size, which on a dataset given a
    quota is the quota rather than the device beneath it.
    """
    point: str
    """Where the volume holding it is mounted, which is what the limit belongs to."""
    projected: typing.NotRequired[int | None]
    """What would be free once the committed content has landed."""
    reading: Freshness
    """What the reading is worth."""
    role: Role
    """Which of the two this is."""


FreshnessAsOf = typing.TypedDict(
    "FreshnessAsOf",
    {
        "as": typing.Literal["as_of"],
        "at": Instant,
    },
)
"""Read across a network share, which answers with what it was last told —
carrying the moment it was taken, so a figure nobody can refresh is at least
dated.
"""


FreshnessLive = typing.TypedDict(
    "FreshnessLive",
    {
        "as": typing.Literal["live"],
    },
)
"""Read off a local disk, so it is true as of now."""


__all__ = [
    "Freshness",
    "FreshnessAsOf",
    "FreshnessLive",
    "Level",
    "Role",
    "Volume",
]
