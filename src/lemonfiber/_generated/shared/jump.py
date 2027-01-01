# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle`, `plugins` and `update` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


type Jump = typing.Literal["major", "minor", "patch", "untellable"]
"""How large a step from one version to another is.

Named after the part of the version that moved rather than after a size, because
that is the fact an operator weighs: a first-number change is where a project puts
the work that breaks configurations, and the two behind it are where it puts the
work that does not.
"""


class UpdateChange(typing.TypedDict):
    """What updating one service would change."""

    because: str
    """What the step means, in the words an operator decides on."""
    current: str
    """The version it is standing on now."""
    irreversible: bool
    """Whether taking it is a step nothing walks back."""
    jump: Jump
    """How large the step between them is."""
    refused: bool
    """Whether lemonfiber refuses to take it at all."""
    service: str
    """The service, by its manifest id, which is also its Compose service name."""
    target: str
    """The version this build pins for it."""


__all__ = [
    "Jump",
    "UpdateChange",
]
