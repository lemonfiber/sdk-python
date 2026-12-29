# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle` and `uninstall` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class StillGoing(typing.TypedDict):
    """A run of a service on its schedule that went on after a stop, which does not reach it."""

    service: str
    """The service it is a run of."""
    stop: str
    """The command that ends it before it ends by itself."""


__all__ = [
    "StillGoing",
]
