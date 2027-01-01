# Copyright (c) 2026 NightWorksIO
"""The `update` envelope, and the shapes only `update` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.changelog_state import Notes
from ..shared.freshness import Volume
from ..shared.jump import UpdateChange
from ..shared.move_offered import MoveOffered, Unclaimed
from ..shared.plugin_proving import PluginProving
from ..shared.seed_severity import Wiring
from ..shared.stack_edit import StackEdit
from ..shared.stack_move_taken import StackMoveTaken
from ..shared.substitution_unran import SubstitutionUnran
from ..shared.unchecked import Unchecked
from ..shared.unread import Unread
from ..shared.unsettled import Unsettled
from ..shared.unstopped import Unstopped
from ..shared.unvetted import Unvetted


type Ending = typing.Literal["updated", "not-fetched", "not-started", "not-reached"]
"""How one service's update ended."""


type Room = RoomMeasured | RoomUnverified
"""Where the container engine keeps what an update pulls, as read before it pulls."""


class RoomMeasured(typing.TypedDict):
    """Measured on the volume the engine named as its own, with room to pull into."""

    found: typing.Literal["measured"]
    volume: Volume
    """The volume, as measured."""


class RoomUnverified(typing.TypedDict):
    """The engine could not say how much room it has, so nothing establishes there is
    enough.
    """

    found: typing.Literal["unverified"]
    reason: str
    """Why it could not be measured."""


class StackUpdateReport(typing.TypedDict):
    """What updating the stack would change, or what a run of it came to."""

    applied: list[UpdateApplied]
    """What became of each service the run reached, in the order it reached them."""
    backs_up: bool
    """Whether the update makes a backup before anything moves, or would once confirmed:
    everything running stops for as long as that takes.
    """
    backup: typing.NotRequired[str | None]
    """Where the backup taken before anything moved was written."""
    changelog: Notes
    """What the release that brought these pins changed.

    The stack this would move to is the one this build carries, and the release
    that carried this build is what says why it moved. An operator weighing a
    stack update is weighing that, and being shown only which image numbers go up
    is being shown the arithmetic rather than the reason.
    """
    changes: list[UpdateChange]
    """What would move, and what taking each step means."""
    claimed: typing.NotRequired[list[Wiring]]
    """Each claim it asked, as a seed reports one: a part somebody else holds reads as
    refused and was left running. On a rehearsal, each claim it would ask.
    """
    confirmed: bool
    """Whether the steps were agreed to, or only shown."""
    guards: typing.NotRequired[list[StackMoveTaken]]
    """Each of lemonfiber's own guards this run moved onto its plugin or brought to this
    release's copy of it, or would once confirmed, for good and with no yes of its own; one it could not move stays on
    offer and says why.
    """
    halted: typing.NotRequired[str | None]
    """Why the stack is not as the run found it, where it is not.

    Two runs end that way and an operator has the same thing to do about either:
    one that met a service which would not come back and stopped there, and one
    where every step succeeded and the stack would not start again afterwards.
    The second is not a failure of the update — `state` still says `Updated`,
    because it is — but the stack came down for the capture and something has to
    say that it is still down.
    """
    held: typing.NotRequired[list[str]]
    """Each service a change moves that the stack holds back, so the run moved none of
    them: each stays a change the next update offers, and its first start runs it on
    the release it is pinned to.
    """
    in_flight: list[str]
    """What the download clients are still working on, named so an operator can
    tell whether the thing they have been waiting for is among them.
    """
    in_flight_unread: typing.NotRequired[list[Unread]]
    """Each download client that did not say what it is downloading, which counts as one still
    downloading.
    """
    interrupted: typing.NotRequired[list[str]]
    """Each download the run interrupted, as it was asked to, named as `in_flight` names
    one.
    """
    interrupted_unread: typing.NotRequired[list[Unread]]
    """Each download client the run stopped, as it was asked to, that had not said what it was
    downloading.
    """
    interrupts: typing.NotRequired[list[str]]
    """Each running service the update stops and starts again, counted in [`Self::offer`]: every
    one while its backup is made, the updated ones among them, and where it makes none each a
    move in place takes the place of.
    """
    left_stopped: typing.NotRequired[list[str]]
    """Each service the run had to start and stopped again, since it did not run before."""
    moved: typing.NotRequired[list[StackMoveTaken]]
    """Each move in place and each update of a plugin this run took, or tried to take and
    could not, with why.
    """
    moves: typing.NotRequired[list[MoveOffered]]
    """Each part this release installs as a plugin that the stack still runs as its own
    service after this run, a move in place on offer, and each plugin still installed at
    another copy than this release's, an update of it on offer: a confirmed update takes
    both.
    """
    offer: str
    """The offer this answers: every step, from the release each service stands on to
    the one it would move to, and each service the update stops, named so that an update
    carrying it back takes those steps and stops those services or is refused.
    """
    proved: typing.NotRequired[list[PluginProving]]
    """Each proof owed a service it started, with what asking it came to; on a rehearsal,
    each it would ask, with nothing.
    """
    proxy: typing.NotRequired[str | None]
    """The one of [`Self::interrupts`] that answers at the household's names, where one does:
    none of them answers while it is stopped.
    """
    pulled_into: typing.NotRequired[Room | None]
    """Where the container engine keeps what the run pulled, as read before the pull:
    nothing for a run that pulled nothing.
    """
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """
    stack_edits: list[StackEdit]
    """Stack files the operator had edited, left as they set them rather than
    overwritten with this build's own, each with the change that was held back.
    """
    state: UpdateState
    """The one word the run comes to."""
    stayed_down: typing.NotRequired[list[SubstitutionUnran]]
    """Each service the run stopped for the backup that its last start did not bring back,
    since the stack holds it back, with why: what it waits for, a proof owed it that did
    not hold, or that no fence or no egress can be written for it.
    """
    stopped: typing.NotRequired[list[str]]
    """Every service it started that was stopped again because a proof owed it did not
    hold.
    """
    unasked: typing.NotRequired[str | None]
    """Why the proofs owed the services it started could not be asked, or what they came
    to could not be kept, where it could not.
    """
    unchecked: typing.NotRequired[list[Unchecked]]
    """Each part lemonfiber's record says it holds whose holder it could not check, left
    running.
    """
    unclaimed: typing.NotRequired[list[Unclaimed]]
    """Each part it could not claim, stopped again unless `unstopped` names it."""
    unsettled: typing.NotRequired[list[Unsettled]]
    """Each step after the act that did not come through, with why and what to do about it, a
    container the stack no longer holds among them that the backup stopped and that does not
    run again. The act held and is not undone for it. Absent where every such step came
    through, where the act owed none, and on a rehearsal.
    """
    unstopped: typing.NotRequired[list[Unstopped]]
    """Every service it started that a claim or a proof did not hold for and that could
    not be stopped again, each with why.
    """
    unvetted: typing.NotRequired[Unvetted | None]
    """The operator's overlay and every service it changes, where there is one: merged
    over the project this run would start, and held to nothing lemonfiber vets.
    """
    watched: typing.NotRequired[str | None]
    """What is said of each monitor the outside watcher lost to the act, its history with it,
    or would lose on a reading, or why it kept one back. Absent where it lost none.
    """


class UpdateEnvelope(typing.TypedDict):
    """The envelope carrying `update`."""

    api_version: int
    data: StackUpdateReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["update"]


type UpdateReversal = typing.Literal["rollback", "restore"]
"""How a service could be put back the way it was.

The distinction is the whole of why this is reported rather than left to be
worked out: pinning the previous image again is a minute's work, and restoring a
backup is an evening. Offering the first where only the second can succeed is
worse than offering nothing, because it is acted on.
"""


type UpdateState = typing.Literal["current", "updates-available", "updated", "partial", "failed"]
"""Where the stack stands against the versions this build pins.

Exactly one of these is true of a run at a time. A surface that had to say
\"updates available, and also partly applied\" would be reporting the question
rather than the answer.
"""


UpdateApplied = typing.TypedDict(
    "UpdateApplied",
    {
        "detail": typing.NotRequired[str | None],
        "ending": Ending,
        "from": str,
        "reversal": UpdateReversal,
        "service": str,
        "to": str,
    },
)
"""What one service's update came to."""


__all__ = [
    "Ending",
    "Room",
    "RoomMeasured",
    "RoomUnverified",
    "StackUpdateReport",
    "UpdateApplied",
    "UpdateEnvelope",
    "UpdateReversal",
    "UpdateState",
]
