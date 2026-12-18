# Copyright (c) 2026 NightWorksIO
"""The `metrics` envelope, and the shapes only `metrics` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.instant import Instant
from ..shared.proof import Proof


class MetricsDashboardStanding(typing.TypedDict):
    """One dashboard generated from the stack, as it stands."""

    address: typing.NotRequired[str | None]
    """Where the web surface draws it, opened as it is: the address pairing material
    carries, then `/metrics/<name>`. Absent where the surface has not been served
    encrypted on the household network.
    """
    drifted: bool
    """Whether its file was changed by hand, or is gone, since it was last written."""
    empty: typing.NotRequired[list[str]]
    """Each of its panels that draws nothing from the store, by its title."""
    name: str
    """What it is named by."""
    title: str
    """What it is titled."""


class MetricsEnvelope(typing.TypedDict):
    """The envelope carrying `metrics`."""

    api_version: int
    data: MetricsReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["metrics"]


class MetricsRenderer(typing.TypedDict):
    """The renderer settled in the stack."""

    drifted: typing.NotRequired[list[str]]
    """Each dashboard it held outside the generated ones, changed from them, or did not hold,
    as its last proof found, by its name.
    """
    service: str
    """The plugin filling `metrics.render`, by its id."""


class MetricsReport(typing.TypedDict):
    """Where the metrics pipeline stands, and what a metrics command did with it."""

    bytes: int
    """The bytes the store holds."""
    dashboards: list[MetricsDashboardStanding]
    """Each dashboard generated from the stack."""
    hosted: bool
    """Whether this machine runs the scraper."""
    keep_days: int
    """How many days are kept."""
    projected_bytes: int
    """The bytes the store is projected to hold: the bytes a day over the last seven days,
    over the days kept.
    """
    proof: Proof
    """Whether the pipeline works, as its last proof found."""
    rehearsed: bool
    """Whether this was a rehearsal: a scrape asked for scrapes nothing."""
    renderer: typing.NotRequired[MetricsRenderer | None]
    """The renderer, where one is settled."""
    state: MetricsState
    """Where it stands."""
    targets: list[MetricsTarget]
    """Each service in the stack, scraped or unmonitored."""
    unaddressed: typing.NotRequired[str | None]
    """Why no dashboard carries an address, and how to serve the web surface so each does."""


type MetricsState = typing.Literal["unconfigured", "healthy", "partial", "stale", "unconfigured-store"]
"""Where the metrics pipeline stands."""


class MetricsTarget(typing.TypedDict):
    """One service in the stack, as the metrics pipeline holds it."""

    dropped: int
    """How many series past the most a target keeps its scrapes read today, dropped."""
    last_scrape: typing.NotRequired[Instant | None]
    """When it was last scraped; absent where it never has been or declares no exporter."""
    missing: typing.NotRequired[list[str]]
    """Each series it declares that its last scrape did not hold."""
    service: str
    """The service, by its id."""
    state: TargetState
    """Whether it answered its last scrape, or declares no exporter."""
    why: typing.NotRequired[str | None]
    """Why its last scrape failed, where it did."""


type TargetState = typing.Literal["up", "down", "unmonitored"]
"""Whether a service answered its last scrape."""


__all__ = [
    "MetricsDashboardStanding",
    "MetricsEnvelope",
    "MetricsRenderer",
    "MetricsReport",
    "MetricsState",
    "MetricsTarget",
    "TargetState",
]
