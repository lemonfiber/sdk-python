# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle`, `plugins`, `preview` and `update` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


type PluginShape = typing.Literal["egress-guard", "render"]
"""A privileged shape lemonfiber writes for a service."""


class PluginTaking(typing.TypedDict):
    """One service taking a privileged shape, as the reading states it."""

    approval: str
    """What approving it is written as, apart from the offer."""
    devices: list[str]
    """The devices it is given."""
    grants: list[str]
    """The kernel capabilities it is given."""
    grouped: bool
    """Whether it is added to the group owning those devices on the engine's host."""
    service: str
    """The service taking it."""
    shape: PluginShape
    """The shape it takes."""


__all__ = [
    "PluginShape",
    "PluginTaking",
]
