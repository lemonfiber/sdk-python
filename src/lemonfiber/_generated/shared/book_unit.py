# Copyright (c) 2026 NightWorksIO
"""The shapes `history`, `plugins` and `undo` all carry.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .instant import Instant


type BookUnit = typing.Literal["book", "author", "series"]
"""What a member asks a curator of books for."""


type MusicUnit = typing.Literal["album", "artist"]
"""What a member asks a curator of music for."""


type UndoDeleted = UndoDeletedGone | UndoDeletedKept | UndoDeletedUnread
"""What became of the files a curator was asked to delete."""


class UndoDeletedGone(typing.TypedDict):
    """None stands where they were."""

    outcome: typing.Literal["gone"]


class UndoDeletedKept(typing.TypedDict):
    """Some still stand where they were."""

    bytes: int
    """How large they are together, in bytes."""
    files: int
    """How many."""
    outcome: typing.Literal["kept"]


class UndoDeletedUnread(typing.TypedDict):
    """Whether they are gone could not be read."""

    outcome: typing.Literal["unread"]
    why: str
    """Why not."""


class UndoDeleting(typing.TypedDict):
    """One title whose files putting a run back deletes."""

    became: typing.NotRequired[UndoDeleted | None]
    """What became of them, once the curator was asked; left out before that."""
    bytes: typing.NotRequired[int | None]
    """How large they were together, in bytes, or null where that is not known."""
    files: typing.NotRequired[int | None]
    """How many files stood for it before, or null where that is not known."""
    reference: str
    """The curator's reference for it."""
    target: str
    """The curator asked to delete them."""
    title: str
    """What it is called."""
    uncounted: typing.NotRequired[str | None]
    """Why there is no number of files; left out where there is one."""
    unit: Unit
    """What the title is."""


class UndoneService(typing.TypedDict):
    """What undoing an update of a plugin does with what one of its services keeps."""

    accounts: bool
    """Whether the household's accounts go back with its data: each password, limit and
    account changed since the update.
    """
    goes_back_to: typing.NotRequired[Instant | None]
    """The moment its data goes back to, just before the update. What it stored since is set
    aside, and comes back where the undo is undone. Null where its data stays as it is.
    """
    service: str
    """The service."""


type Unit = UnitMusic | UnitBooks
"""What one ask is for, within its medium."""


class UnitBooks(typing.TypedDict):
    """A book, a whole author or a series."""

    medium: typing.Literal["books"]
    unit: BookUnit


class UnitMusic(typing.TypedDict):
    """An album or a whole artist."""

    medium: typing.Literal["music"]
    unit: MusicUnit


UndoneUpdate = typing.TypedDict(
    "UndoneUpdate",
    {
        "from": str,
        "plugin": str,
        "services": list[UndoneService],
        "to": str,
    },
)
"""An update of a plugin that can be undone, or was: the versions it goes between, and what
becomes of the data of each service.
"""


__all__ = [
    "BookUnit",
    "MusicUnit",
    "UndoDeleted",
    "UndoDeletedGone",
    "UndoDeletedKept",
    "UndoDeletedUnread",
    "UndoDeleting",
    "UndoneService",
    "UndoneUpdate",
    "Unit",
    "UnitBooks",
    "UnitMusic",
]
