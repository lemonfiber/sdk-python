# Copyright (c) 2026 NightWorksIO
"""The `upkeep` envelope, and the shapes only `upkeep` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.answer import Sharing
from ..shared.installed import UpdateReport


class UpkeepEnvelope(typing.TypedDict):
    """The envelope carrying `upkeep`."""

    api_version: int
    data: UpkeepReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["upkeep"]


class UpkeepReport(typing.TypedDict):
    """What one wake came to."""

    line: typing.NotRequired[Sharing | None]
    """What the line carried and how it is shared, where it could be read."""
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """
    unread: typing.NotRequired[str | None]
    """Why the line could not be read, where it could not."""
    update: UpdateReport
    """Where this copy of lemonfiber stands against the newest one known."""


__all__ = [
    "UpkeepEnvelope",
    "UpkeepReport",
]
