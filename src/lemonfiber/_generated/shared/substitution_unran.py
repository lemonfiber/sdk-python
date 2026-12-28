# Copyright (c) 2026 NightWorksIO
"""The shapes `substitution` and `update` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class SubstitutionUnran(typing.TypedDict):
    """A part a substitution was to stop or start and could not."""

    because: str
    """Why it was not."""
    service: str
    """The part's service."""


__all__ = [
    "SubstitutionUnran",
]
