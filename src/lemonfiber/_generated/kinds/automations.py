# Copyright (c) 2026 NightWorksIO
"""The `automations` envelope, and the shapes only `automations` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.proof import Proof


class Automation(typing.TypedDict):
    """One automation this stack runs."""

    kind: AutomationKind
    """What it does."""
    name: str
    """What runs it, by the service id it runs under."""
    proof: Proof
    """Whether it works."""


type AutomationKind = typing.Literal[
    "cross-seed", "announce", "quality-sync", "cleanup", "playback-stats", "metrics"
]
"""What an automation does."""


class AutomationsEnvelope(typing.TypedDict):
    """The envelope carrying `automations`."""

    api_version: int
    data: AutomationsReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["automations"]


class AutomationsReport(typing.TypedDict):
    """Each automation this stack runs, and none it does not."""

    automations: list[Automation]
    """Each automation, by its kind, its name and its proof."""


__all__ = [
    "Automation",
    "AutomationKind",
    "AutomationsEnvelope",
    "AutomationsReport",
]
