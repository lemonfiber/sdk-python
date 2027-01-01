# Copyright (c) 2026 NightWorksIO
"""The `administrator-reset` envelope, and the shapes only `administrator-reset` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.reset_signed_out import ResetSignedOut


class AdministratorReset(typing.TypedDict):
    """What resetting another administrator of the media server came to. Answered on the command
    line alone.
    """

    name: str
    """Whose account."""
    password: typing.NotRequired[OncePassword | None]
    """Their new password, to pass on: it is not shown again. Absent on a rehearsal."""
    rehearsed: bool
    """Whether this is what would come of it, nothing having been changed."""
    restored: bool
    """Whether this gave the account the administrator's right back, which an earlier reset
    that was cut off had left owing.
    """
    signed_out: list[ResetSignedOut]
    """Where they were signed out and where not."""


class AdministratorResetEnvelope(typing.TypedDict):
    """The envelope carrying `administrator-reset`."""

    api_version: int
    data: AdministratorReset
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["administrator-reset"]


type OncePassword = str
"""A password shown once: to the operator, in the answer to the command that set it.

It has no `Debug` that prints it, and nothing here writes it anywhere.
"""


__all__ = [
    "AdministratorReset",
    "AdministratorResetEnvelope",
    "OncePassword",
]
