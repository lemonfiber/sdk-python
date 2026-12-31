# Copyright (c) 2026 NightWorksIO
"""The `stored` envelope, and the shapes only `stored` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.uninstall_backups import UninstallBackups


class Kept(typing.TypedDict):
    """One thing lemonfiber keeps on this machine."""

    at: str
    """Where it is, in full."""
    secret: bool
    """Whether it holds a credential, which is what decides how carefully a copy of
    it has to be treated.
    """
    what: str
    """What it is, in the operator's words."""
    why: str
    """Why it is kept."""


class Root(typing.TypedDict):
    """A directory everything lemonfiber keeps sits under."""

    at: str
    """The directory itself."""
    what: str
    """What lives under it, and what losing it would cost."""


class Stored(typing.TypedDict):
    """Everything lemonfiber keeps on this machine, and what became of it."""

    agreement: typing.NotRequired[str | None]
    """What this listing names itself, where a removal was asked for and the container engine did
    not say whether a service still runs: given back as `unseen`, exactly this goes all the
    same.
    """
    backup: str
    """That a removal makes no backup, and how to keep what it takes."""
    beside: list[StoredBeside]
    """What is on this machine that is not lemonfiber's to keep or remove."""
    jobs: typing.NotRequired[list[StoredJob] | None]
    """Each job this machine keeps running for lemonfiber, which a removal takes off it but
    for another installation's. Nothing where they could not be read.
    """
    kept: list[Kept]
    """Each thing kept, configuration first and then what can be made again."""
    only_backups: typing.NotRequired[UninstallBackups | None]
    """The backups, where they are all that is left of what lemonfiber keeps here."""
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """
    removal: StoredRemoval
    """Whether this run removed any of it."""
    roots: list[Root]
    """The two directories all of it lives under."""
    running: typing.NotRequired[list[str] | None]
    """Each service still running, by its id, which a removal is refused for. Nothing where
    the container engine did not say.
    """
    services: list[StoredService]
    """Each service whose own files lie in those directories, and so go with them."""


class StoredBeside(typing.TypedDict):
    """Something on this machine that lemonfiber neither keeps nor removes."""

    what: str
    """What it is."""
    why: str
    """Whose it is, and why it is not lemonfiber's to take away."""


class StoredEnvelope(typing.TypedDict):
    """The envelope carrying `stored`."""

    api_version: int
    data: Stored
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["stored"]


class StoredJob(typing.TypedDict):
    """A job this machine keeps running for lemonfiber."""

    kept: typing.NotRequired[str | None]
    """Why a removal leaves it, where it is another installation's."""
    name: str
    """The name it is installed under."""
    what: str
    """What it does."""


class StoredLeft(typing.TypedDict):
    """Something a removal could not take away."""

    at: str
    """The path that is still there."""
    why: str
    """What the machine said about it, so it can be finished by hand."""


type StoredRemoval = StoredRemovalNotAsked | StoredRemovalUnconfirmed | StoredRemovalDone
"""Whether anything was removed on this run, and what became of it."""


class StoredRemovalDone(typing.TypedDict):
    """Carried out."""

    gone: list[str]
    """The directories that are gone."""
    left: list[StoredLeft]
    """What could not be removed, each with the reason."""
    state: typing.Literal["done"]


class StoredRemovalNotAsked(typing.TypedDict):
    """Nobody asked. This is a listing."""

    state: typing.Literal["not-asked"]


class StoredRemovalUnconfirmed(typing.TypedDict):
    """Asked for without the agreement it takes, so nothing was touched."""

    state: typing.Literal["unconfirmed"]


class StoredService(typing.TypedDict):
    """A service's own files among what is kept: what it wrote itself, which nothing can make
    again.
    """

    at: list[str]
    """Each directory of its own there is."""
    service: str
    """The service, by its id."""


__all__ = [
    "Kept",
    "Root",
    "Stored",
    "StoredBeside",
    "StoredEnvelope",
    "StoredJob",
    "StoredLeft",
    "StoredRemoval",
    "StoredRemovalDone",
    "StoredRemovalNotAsked",
    "StoredRemovalUnconfirmed",
    "StoredService",
]
