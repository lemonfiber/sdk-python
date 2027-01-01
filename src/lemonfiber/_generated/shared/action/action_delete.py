# Copyright (c) 2026 NightWorksIO
"""Some of the shapes `plugins` and `undo` both carry; `shared.action` gathers them all.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..book_unit import Unit
from ..credential_grant_state import GrantOwner
from ..curator_id import CuratorId
from ..instant import Instant


type Action = (
    ActionRemove
    | ActionRestore
    | ActionDelete
    | ActionWithdraw
    | ActionRewind
    | ActionReseed
    | ActionMoveBack
    | ActionRenameBack
    | ActionKeepCopy
    | ActionRepin
    | ActionReconfigure
    | ActionRevoke
    | ActionReinstate
    | ActionRevokeDevice
    | ActionReinstateDevice
    | ActionPushEndpoint
    | ActionKeepMetadata
    | ActionLetIn
    | ActionLeaveCleaned
    | ActionResettle
    | ActionRegrab
    | ActionUnask
    | ActionRegrant
    | ActionRehold
    | ActionUnreplaced
    | ActionUnrepinned
    | ActionUnmoved
    | ActionRun
    | ActionUnrouted
    | ActionUnsynced
    | ActionLeave
)
"""What an undo does.

Tagged by what it does rather than by the field it sits in, so a reader parsing
one branches on a word rather than on which keys are present.
"""


class ActionDelete(typing.TypedDict):
    """Remove a path that was created."""

    does: typing.Literal["delete"]
    path: str
    """The path to remove."""


class ActionKeepCopy(typing.TypedDict):
    """Keep the copy of a volume where it is: the volume was never changed, so nothing
    is put back.
    """

    does: typing.Literal["keep-copy"]
    to: str
    """Where the copy is."""
    volume: str
    """The volume it was copied from."""


class ActionKeepMetadata(typing.TypedDict):
    """Leave the authenticator metadata imported as it stands.

    Worked out so the record of an import has a reversal to name, and never carried
    out: an older file would bring back what the newer one changed.
    """

    does: typing.Literal["keep-metadata"]
    serial: int
    """The serial number of the file imported."""


class ActionLeave(typing.TypedDict):
    """Leave the operator's overlay as it is.

    Worked out so the record of a change to it has a reversal to name, and never
    carried out: lemonfiber does not write the operator's own file.
    """

    does: typing.Literal["leave"]
    path: str
    """The overlay."""


class ActionLeaveCleaned(typing.TypedDict):
    """Leave a file library cleanup deleted as it stands.

    Worked out so the record of a cleanup has a reversal to name, and never carried out:
    a fresh request fetches the title again.
    """

    does: typing.Literal["leave-cleaned"]
    path: str
    """Where the file was."""


class ActionLetIn(typing.TypedDict):
    """Leave a device a member let in as it stands.

    Worked out so the record of an approval has a reversal to name, and never carried
    out: the device holds its own session at the media server.
    """

    does: typing.Literal["let-in"]
    member: str
    """The member, by the name they are known by."""


class ActionPushEndpoint(typing.TypedDict):
    """Leave a push endpoint as it stands.

    Worked out so the record of a registration or a removal has a reversal to name, and
    never carried out: only the phone holds what a registration is made from.
    """

    does: typing.Literal["push-endpoint"]
    name: str
    """The endpoint's name."""


class ActionReconfigure(typing.TypedDict):
    """Put one field of a service's own resource back to what it held.

    The only reversal that needs the service itself: the value lives inside it,
    and nothing on the host can write it. A reversal that cannot reach the
    service says so rather than reporting the field restored.
    """

    does: typing.Literal["reconfigure"]
    field: str
    """The field to put back."""
    id: str
    """The identifier to change."""
    resource: str
    """The kind of resource."""
    value: typing.NotRequired[str | None]
    """What to put back, or `None` where it held nothing."""


class ActionRegrab(typing.TypedDict):
    """Ask a curator to grab a release again by its fingerprint and lift its blocklist
    entry.
    """

    does: typing.Literal["regrab"]
    kind: VideoKind
    """The kind of media the curator files it as."""
    release: str
    """The release's fingerprint."""
    title: CuratorId
    """The curator's id for the title."""


class ActionRegrant(typing.TypedDict):
    """Give a grant back to a plugin, or end one it was given."""

    does: typing.Literal["regrant"]
    give: bool
    """Whether to give it, rather than end it."""
    grant: PluginGrant
    """The grant, by the setting the credential is held under."""
    plugin: str
    """The plugin the grant is of."""


class ActionRehold(typing.TypedDict):
    """Put a secret in the secret store back to the value it held."""

    does: typing.Literal["rehold"]
    earlier: typing.NotRequired[str | None]
    """The fingerprint of the value to put back, or `None` to forget it."""
    filed: typing.NotRequired[str | None]
    """The environment file's setting it goes back to, where it was moved out of one."""
    kept: typing.NotRequired[str | None]
    """The fingerprint of what lemonfiber kept, which has to still be there."""
    name: str
    """The secret's name."""


class ActionReinstate(typing.TypedDict):
    """Make a revoked key good again.

    Worked out so the record of a revoke has a reversal to name, and never carried
    out: a key is revoked because something should stop holding it, and reinstating
    it would hand back what the revoke took away. Whatever still needs a key is
    minted a new one.
    """

    does: typing.Literal["reinstate"]
    name: str
    """The key's name."""


class ActionReinstateDevice(typing.TypedDict):
    """Make a revoked device key good again.

    Worked out so the record of a revoke has a reversal to name, and never carried
    out, for the reason [`Action::Reinstate`] never is.
    """

    does: typing.Literal["reinstate-device"]
    name: str
    """The device key's name."""


class ActionRemove(typing.TypedDict):
    """Remove the resource that was created."""

    does: typing.Literal["remove"]
    id: str
    """The identifier to remove."""
    resource: str
    """The kind of resource."""


class ActionRepin(typing.TypedDict):
    """Pin a service back to the version it was standing on.

    The one reversal nothing in this product carries out. Which version runs is
    decided by the materialised stack and by what Compose was told to start, and
    a reversal of settings and files reaches neither — so this is worked out,
    reported, and left for the operator rather than attempted.
    """

    current: str
    """The version this run moved it to, which has to still be the one running
    for putting the old one back to be putting anything back.
    """
    does: typing.Literal["repin"]
    previous: str
    """The version to put back."""


class ActionReseed(typing.TypedDict):
    """Write the value the secret store holds of a plugin's minted secret back into a
    starting file, where the shipped file puts the placeholder.

    Only where the line it stands on still holds the value that was written, or a hash of
    it. The rest of the file is the service's to write, and is kept as it is.
    """

    does: typing.Literal["reseed"]
    path: str
    """The file to write back."""
    plugin: str
    """The plugin the secret is of."""
    secret: str
    """The secret, by its id."""
    written: int
    """The checksum of the file as lemonfiber wrote it."""


class ActionResettle(typing.TypedDict):
    """Put a setting in the settings store back to what it held."""

    does: typing.Literal["resettle"]
    filed: typing.NotRequired[str | None]
    """The environment file's setting it goes back to, where it was moved out of one."""
    name: str
    """The setting's name."""
    recorded: typing.NotRequired[str | None]
    """What lemonfiber recorded, which has to still be there."""
    value: typing.NotRequired[str | None]
    """What to put back, or `None` to clear it."""


class ActionRestore(typing.TypedDict):
    """Restore a value, or remove it where there was none before (`None`)."""

    does: typing.Literal["restore"]
    key: str
    """The setting to restore."""
    value: typing.NotRequired[str | None]
    """What to restore it to, or `None` to remove it."""
    wrote: str
    """What lemonfiber put there, which has to still be there for putting the
    old value back to be putting anything back.

    Carried so that a reversal can ask whether it is undoing its own work.
    Without it a reversal knows only what it would like the setting to say,
    and a setting the operator has since chosen for themselves reads exactly
    like one nobody has touched.
    """


class ActionRevoke(typing.TypedDict):
    """Revoke the key a mint made."""

    does: typing.Literal["revoke"]
    name: str
    """The key's name."""


class ActionRevokeDevice(typing.TypedDict):
    """Revoke the device key a registration made."""

    does: typing.Literal["revoke-device"]
    name: str
    """The device key's name."""


class ActionRewind(typing.TypedDict):
    """Write a file back to what it held before lemonfiber wrote over it.

    Only where it still holds what was written. One written since is somebody
    else's work now, and is left exactly as it is.
    """

    does: typing.Literal["rewind"]
    path: str
    """The file to write back."""
    previous: str
    """What to write back into it."""
    written: int
    """The checksum of what lemonfiber wrote, which has to still be what is there
    for writing the old text back to be undoing lemonfiber's own work.
    """


class ActionRun(typing.TypedDict):
    """Start a service again, or stop it again."""

    does: typing.Literal["run"]
    running: bool
    """Whether it is left running."""
    service: str
    """The service."""


class ActionUnask(typing.TypedDict):
    """Ask a curator to remove what a member asked it for, and take the ask the core
    keeps for it off the household list; nothing where the curator held some of it
    before.
    """

    does: typing.Literal["unask"]
    kept: str
    """The ask the core keeps for it, by its reference."""
    reference: str
    """The curator's reference for it."""
    unit: Unit
    """What was asked for."""
    whole: bool
    """Whether the curator held none of it before."""


class ActionUnmoved(typing.TypedDict):
    """Leave one of lemonfiber's own guards on its plugin.

    Worked out so the record of the move has a reversal to name, and never carried out:
    the release that moved the guard moves it for good.
    """

    does: typing.Literal["unmoved"]
    service: str
    """The stack's own service the guard's plugin took the place of."""


class ActionUnrepinned(typing.TypedDict):
    """Leave the certificate paired phones pin as it is.

    Worked out so the record of a replacement has a reversal to name, and never carried
    out: a phone paired against the one it replaced is paired again instead.
    """

    does: typing.Literal["unrepinned"]


class ActionUnreplaced(typing.TypedDict):
    """Leave the media server's internal certificate as it is.

    Worked out so the record of a replacement has a reversal to name, and never carried
    out: the certificate is put back only by replacing it again.
    """

    does: typing.Literal["unreplaced"]
    service: str
    """The media server's service."""


class ActionUnrouted(typing.TypedDict):
    """Leave a service's way out of the machine as an apply handed it.

    Worked out so the record of handing it has a reversal to name, and never carried
    out: the next apply hands it the route the stack comes to.
    """

    does: typing.Literal["unrouted"]
    service: str
    """The service."""


class ActionUnsynced(typing.TypedDict):
    """Leave a curator as a quality sync left it.

    Worked out so the record of a sync has a reversal to name, and never carried out:
    a curator is put back by syncing it again.
    """

    curator: str
    """The curator, by name."""
    does: typing.Literal["unsynced"]


class ActionWithdraw(typing.TypedDict):
    """Take a region lemonfiber wrote back out of the file it was written into.

    Only where the region is still what was written. One that was edited since, or
    whose markers were, is somebody else's work now, and is left exactly as it is.
    """

    does: typing.Literal["withdraw"]
    key: str
    """The same file beneath the stack directory, as the record of what lemonfiber
    materialised names it.
    """
    owner: str
    """Whose region it is, as its markers name it."""
    path: str
    """The file the region is in."""
    written: int
    """The checksum of what was written between the markers, which has to still be
    what is there for taking it out to be taking out lemonfiber's own work.
    """


class Undo(typing.TypedDict):
    """A single reversal, for the surface to carry out."""

    action: Action
    """What reversing it does."""
    target: str
    """The service or file to reverse it against."""


class UndoLeft(typing.TypedDict):
    """One change a reversal did not put back, and why it did not."""

    because: str
    """Why it is still standing, in the operator's terms."""
    target: str
    """What the change was against — a service, or lemonfiber's own environment file."""


type VideoKind = typing.Literal["tv", "movies"]
"""Whether a title a curator of video files is a series or a film, as a document that
names one of those two alone publishes it.
"""


ActionMoveBack = typing.TypedDict(
    "ActionMoveBack",
    {
        "does": typing.Literal["move-back"],
        "from": str,
        "to": str,
    },
)
"""Move a service's state back to where it was.

Only where nothing has taken its old place, and only from where it was moved to.
"""


ActionRenameBack = typing.TypedDict(
    "ActionRenameBack",
    {
        "does": typing.Literal["rename-back"],
        "from": str,
        "to": str,
    },
)
"""Move a value in the environment file back to the key it was under.

Only where the key it is under now holds a value and the one it goes back to holds
none.
"""


PluginGrant = typing.TypedDict(
    "PluginGrant",
    {
        "asks": typing.NotRequired[str | None],
        "at": typing.NotRequired[Instant | None],
        "credential": str,
        "for": str,
        "of": typing.NotRequired[str | None],
        "owner": typing.NotRequired[GrantOwner],
    },
)
"""A credential the operator granted a third-party plugin, another service's or the
operator's own, named by the setting it is held under and never by its value.
"""


__all__ = [
    "Action",
    "ActionDelete",
    "ActionKeepCopy",
    "ActionKeepMetadata",
    "ActionLeave",
    "ActionLeaveCleaned",
    "ActionLetIn",
    "ActionMoveBack",
    "ActionPushEndpoint",
    "ActionReconfigure",
    "ActionRegrab",
    "ActionRegrant",
    "ActionRehold",
    "ActionReinstate",
    "ActionReinstateDevice",
    "ActionRemove",
    "ActionRenameBack",
    "ActionRepin",
    "ActionReseed",
    "ActionResettle",
    "ActionRestore",
    "ActionRevoke",
    "ActionRevokeDevice",
    "ActionRewind",
    "ActionRun",
    "ActionUnask",
    "ActionUnmoved",
    "ActionUnrepinned",
    "ActionUnreplaced",
    "ActionUnrouted",
    "ActionUnsynced",
    "ActionWithdraw",
    "PluginGrant",
    "Undo",
    "UndoLeft",
    "VideoKind",
]
