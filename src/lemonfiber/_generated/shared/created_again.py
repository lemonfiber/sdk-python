# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle` and `substitution` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class CreatedAgain(typing.TypedDict):
    """One service whose container is created again before a start."""

    running: bool
    """Whether it still runs: inside the network of one that stopped, so without a network
    since then. What it was doing is interrupted.
    """
    service: str
    """The service."""


__all__ = [
    "CreatedAgain",
]
