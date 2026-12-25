# Copyright (c) 2026 NightWorksIO
"""The shapes `lifecycle` and `update` both carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .plugin_shape import PluginTaking


class MoveOffered(typing.TypedDict):
    """A move in place the bundle offers: the plugin and the stack's own service of its id it
    would take the place of.
    """

    approvals: typing.NotRequired[list[str]]
    """Every approval its install's reading lists, each given apart from the offer, where
    an update read its install.
    """
    configured_by: typing.NotRequired[str | None]
    """The part's adapter that writes the configuration the service reads, where one does:
    it runs only once the move is taken, so until then the service starts without what
    that configuration holds, the credentials it reaches other services with included.
    """
    plugin: str
    """The plugin the bundle installs."""
    service: str
    """The stack's own service it would take the place of, under the same container name,
    configuration directory, data and names.
    """
    taking: typing.NotRequired[list[PluginTaking]]
    """Every service its install has take a privileged shape, with what the shape gives,
    where an update read its install.
    """


class Unclaimed(typing.TypedDict):
    """A part a first start could not claim, stopped again unless `unstopped` names it still
    running.
    """

    adapter: typing.NotRequired[str | None]
    """The service speaking `owner.claim` in front of it, which was asked to claim it; none
    where what is installed or what is held back could not be read to find it.
    """
    service: str
    """The service nobody it trusts holds."""
    why: str
    """Why it is not lemonfiber's: open still, a claim that failed, an adapter that did not
    answer, or what would say so could not be read.
    """


__all__ = [
    "MoveOffered",
    "Unclaimed",
]
