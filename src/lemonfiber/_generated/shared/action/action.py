# Copyright (c) 2026 NightWorksIO
"""Some of the shapes `plugins` and `undo` both carry; `shared.action` gathers them all.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .action_delete import (
    ActionDelete,
    ActionKeepCopy,
    ActionKeepMetadata,
    ActionLeave,
    ActionLeaveCleaned,
    ActionLetIn,
    ActionMoveBack,
    ActionPushEndpoint,
    ActionReconfigure,
    ActionRegrab,
    ActionRegrant,
    ActionRehold,
    ActionReinstate,
    ActionReinstateDevice,
    ActionRemove,
    ActionRenameBack,
    ActionRepin,
    ActionReseed,
    ActionResettle,
    ActionRestore,
    ActionRevoke,
    ActionRevokeDevice,
    ActionRewind,
    ActionRun,
    ActionUnask,
    ActionUnmoved,
    ActionUnrepinned,
    ActionUnreplaced,
    ActionUnrouted,
    ActionUnsynced,
    ActionWithdraw,
)
from ..credential_grant_ended import CredentialGrantEnded
from ..credential_grant_state import CredentialGranted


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


class UndoNoted(typing.TypedDict):
    """What putting one change back means beyond the change itself."""

    because: str
    """What goes back, what does not go with it, and what to do instead."""
    target: str
    """What the change was against."""


class UndoReversal(typing.TypedDict):
    """What putting a run back came to.

    A report rather than a bare list, because it is what an envelope carries and an
    envelope carries a document. Two lists, and the second is the one that matters when
    it is not empty: what went back, and what did not with the reason it did not.
    """

    ended: typing.NotRequired[list[CredentialGrantEnded]]
    """Every grant to a third-party plugin putting these changes back ended, or would end;
    each says the plugin may still hold the credential.
    """
    given: typing.NotRequired[list[CredentialGranted]]
    """Every grant to a third-party plugin putting these changes back gave again, or would
    give again.
    """
    left: list[UndoLeft]
    """What was not put back, each with the reason it was not.

    A reversal an operator asked for by name has to say what it did *not* do. Five
    changes asked back and three carried out is a machine in a state nobody has been
    told about, and \"some of it worked\" is the sentence that makes somebody go
    looking by hand. Empty where everything went back, which is the common case.

    On a run that only said what it would do, this is what it cannot promise: a
    change that goes back through the service that made it goes back only where that
    service is answering, and a rehearsal has not asked one.
    """
    noted: typing.NotRequired[list[UndoNoted]]
    """What putting these changes back means beyond the changes themselves.

    Empty on almost every run. What lands here is a change the judgement can put
    back in full and that still leaves something behind — the one in force today
    being a setting that re-points where data lives, which goes back while the
    library stays exactly where it was moved to.

    Neither list above can carry it. It did not fail to go back, so it is not what
    was left; and reporting only that it went back would send an operator looking
    for their files at an address that no longer names them.
    """
    rehearsed: bool
    """Whether this run only said what it would put back.

    A flag rather than a second shape, because the two lists mean the same thing
    either way and a caller reading them should read one document. What changes is
    the tense a surface says them in.
    """
    reversed: list[Undo]
    """What was put back, in the order it was — or, on a run that only said what it
    would do, what would go back.
    """


__all__ = [
    "Action",
    "Undo",
    "UndoLeft",
    "UndoNoted",
    "UndoReversal",
]
