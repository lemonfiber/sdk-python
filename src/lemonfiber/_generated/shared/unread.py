# Copyright (c) 2026 NightWorksIO
"""The shapes `config`, `in-flight`, `uninstall` and `update` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .dashboard_protocol import DashboardProtocol


class Unread(typing.TypedDict):
    """A download client a stop would stop that did not say what it is downloading."""

    because: UnreadBecause
    """Why it did not say."""
    protocol: DashboardProtocol
    """The kind of client it is."""
    service: str
    """The client, by the service it runs as."""


type UnreadBecause = typing.Literal["silent", "refused", "unasked"]
"""Why a download client did not say what it is downloading."""


__all__ = [
    "Unread",
    "UnreadBecause",
]
