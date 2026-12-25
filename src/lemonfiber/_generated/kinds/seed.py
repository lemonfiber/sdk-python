# Copyright (c) 2026 NightWorksIO
"""The `seed` envelope, and the shapes only `seed` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.seed_severity import Wiring


type Assessment = typing.Literal["assessed", "unassessable"]
"""Whether a pass could assess drift — whether it had the record of what lemonfiber
last wrote to compare against.
"""


class SeedEnvelope(typing.TypedDict):
    """The envelope carrying `seed`."""

    api_version: int
    data: SeedReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["seed"]


class SeedReport(typing.TypedDict):
    """What a seed pass amounted to."""

    assessment: Assessment
    """Whether drift could be assessed, or the expected-state record was lost."""
    rehearsed: bool
    """Whether this pass only said what it would do.

    A flag rather than a second shape, because every connection above means the
    same thing either way: what the service holds is what it holds, and what
    lemonfiber would write is what it would write. What changes is that two of the
    states are reachable only here, and that the last line of the report is an
    instruction to run it for real rather than to run it again.
    """
    wirings: list[Wiring]
    """Every connection attempted, and how each turned out."""


__all__ = [
    "Assessment",
    "SeedEnvelope",
    "SeedReport",
]
