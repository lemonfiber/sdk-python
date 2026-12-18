# Copyright (c) 2026 NightWorksIO
"""The `metrics-dashboard` envelope, and the shapes only `metrics-dashboard` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class MetricsDashboard(typing.TypedDict):
    """One dashboard, its panels drawn over a range for the web surface."""

    name: str
    """What it is named by."""
    panels: list[MetricsPanel]
    """Its panels, in order."""
    range: int
    """The whole seconds it is drawn over, ending now."""
    step: int
    """The whole seconds between its points."""
    title: str
    """What it is titled."""


class MetricsDashboardEnvelope(typing.TypedDict):
    """The envelope carrying `metrics-dashboard`."""

    api_version: int
    data: MetricsDashboard
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["metrics-dashboard"]


class MetricsPanel(typing.TypedDict):
    """One panel of a dashboard, drawn."""

    query: str
    """The query it draws."""
    series: list[MetricsSeries]
    """Each series it draws."""
    title: str
    """What it is titled."""
    why: typing.NotRequired[str | None]
    """Why it draws nothing, where its query was refused."""


class MetricsPoint(typing.TypedDict):
    """One point of a series."""

    at: int
    """When, in whole Unix seconds."""
    value: float
    """Its value, always finite."""


class MetricsSeries(typing.TypedDict):
    """One series a panel draws."""

    labels: dict[str, str]
    """Its labels."""
    points: list[MetricsPoint]
    """Its points, oldest first; a value that is not a finite number is not drawn."""


__all__ = [
    "MetricsDashboard",
    "MetricsDashboardEnvelope",
    "MetricsPanel",
    "MetricsPoint",
    "MetricsSeries",
]
