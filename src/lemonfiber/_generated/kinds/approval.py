# Copyright (c) 2026 NightWorksIO
"""The `approval` envelope, and the shapes only `approval` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class ApprovalEnvelope(typing.TypedDict):
    """The envelope carrying `approval`."""

    api_version: int
    data: ApprovalReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["approval"]


class ApprovalReport(typing.TypedDict):
    """What a member's approval of the code another device shows came to, in the household's
    words alone: never the code, a token or a session.
    """

    approved: bool
    """Whether the device may play now on the member's own account."""
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done."""


__all__ = [
    "ApprovalEnvelope",
    "ApprovalReport",
]
