# Copyright (c) 2026 NightWorksIO
"""The `lifecycle` envelope, and the shapes only `lifecycle` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.condition import Condition
from ..shared.conflict_report import ConflictReport
from ..shared.created_again import CreatedAgain
from ..shared.dropped import Plan, UpInstallOffered
from ..shared.forwarded import Forwarded
from ..shared.move_offered import MoveOffered, Unclaimed
from ..shared.plugin_proving import PluginProving
from ..shared.seed_severity import Wiring
from ..shared.service import Service
from ..shared.stack_edit import StackEdit
from ..shared.stack_move_taken import StackMoveTaken
from ..shared.still_going import StillGoing
from ..shared.unchecked import Unchecked
from ..shared.unsettled import Unsettled
from ..shared.unstopped import Unstopped
from ..shared.unvetted import Unvetted
from ..shared.waiting import Waiting


class Down(typing.TypedDict):
    """A service a start brought up that did not stay up."""

    because: typing.NotRequired[str | None]
    """What the disk it keeps its files on says of it, where that is too full to start on."""
    how: Fell
    """How it was seen not to stay up."""
    name: str
    """What it is called in front of an operator."""
    said: typing.NotRequired[list[str]]
    """The last lines it wrote, each cut to a length and with each value the secret store holds
    withheld; none to a key or a member, neither of which is handed them.
    """
    service: str
    """The service."""


type Fell = typing.Literal["keeps-restarting", "stopped", "undecided"]
"""How a service was seen not to stay up."""


class LeftOver(typing.TypedDict):
    """A container the engine holds for the project of a service neither the project nor the
    operator's overlay declares.
    """

    cut_off: typing.NotRequired[bool]
    """Whether a start takes away the network it runs on, because a network of the project
    needs its addresses.
    """
    remove: str
    """The command that removes it."""
    service: str
    """The service the engine reports it under."""


class LifecycleEnvelope(typing.TypedDict):
    """The envelope carrying `lifecycle`."""

    api_version: int
    data: LifecycleReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["lifecycle"]


class LifecycleReport(typing.TypedDict):
    """What a lifecycle command did, or would have done."""

    action: str
    """The Compose subcommand that was run."""
    claimed: typing.NotRequired[list[Wiring]]
    """Each claim it asked, as a seed reports one: a part somebody else holds reads as
    refused and was left running. On a rehearsal, each claim it would ask.
    """
    command: list[str]
    """The exact command, so what happened is never a matter of trust."""
    compose_said: typing.NotRequired[str | None]
    """The last lines Compose wrote where the command it ran did not succeed, each value the
    secret store holds withheld. Absent where it succeeded, said nothing or did not run.
    """
    condition: typing.NotRequired[Condition | None]
    """What those services amount to, as one word."""
    created_again: typing.NotRequired[list[CreatedAgain]]
    """Each stopped service whose container is created again before it starts, because a
    network of the project it was on is gone or was made anew, or on a rehearsal would be:
    what it keeps in its volumes stays. With each, every service inside its network, of
    which one may still run. Empty for an action that starts nothing.
    """
    down: typing.NotRequired[list[Down]]
    """Each service this start brought up that did not stay up. Where one is named, the start
    did not succeed.
    """
    fencing: typing.NotRequired[str | None]
    """Why the addresses of the engine's host were not asked or not kept for a fence, where
    a service is fenced and they were not; on a rehearsal, that a start asks the engine
    first. Absent for every other action.
    """
    forwarded: typing.NotRequired[Forwarded | None]
    """The VPN's forwarded port before the start and after it, and whether every client
    takes it, where the guard forwards one or the clients took one before.
    """
    forwarding: typing.NotRequired[str | None]
    """What starting the stack did about the VPN's forwarded port, where it did
    anything. Absent in the ordinary case — the client was already on it, or
    there is no tunnel to forward through — and a sentence where the client was
    moved, or could not be.
    """
    guards: typing.NotRequired[list[StackMoveTaken]]
    """Each of lemonfiber's own guards this act moved onto its plugin or brought to this
    release's copy of it, or on a rehearsal would, for good and with no yes of its own; one it could not move stays on
    offer and says why.
    """
    held: typing.NotRequired[str | None]
    """Why nothing was run, where a start declined to run anything.

    Absent for every ordinary command, which is what makes it readable: a
    lifecycle report with an empty plan and a status of nothing is a report of
    something that did not happen, and without this there is nowhere to say
    whether that was a fault or the correct answer. A start at a login declines
    for three reasons the operator would each act on differently — the stack was
    stopped on purpose, autostart was never asked for, or this machine is on its
    battery and nobody said to start anyway — and a run nobody is watching has to
    leave the reason somewhere a reader finds later.
    """
    installing: typing.NotRequired[list[UpInstallOffered]]
    """Each part this build carries that the forms hold and this machine has never run,
    offered as an install from the build, offline, before anything of the forms is
    written or started; answered by [`Self::offer`].
    """
    left_over: typing.NotRequired[list[LeftOver]]
    """Each container of the project whose service neither the project nor the operator's
    overlay declares, which lemonfiber leaves alone. Empty for every action but a start.
    """
    moves: typing.NotRequired[list[MoveOffered]]
    """Each part this release installs as a plugin that the stack still runs as its own
    service, a move in place on offer, and each plugin installed at another copy than
    this release's, an update of it on offer: named by every start and taken by none.
    """
    narrowed: typing.NotRequired[str | None]
    """What a start that names fewer forms than the one before it stops lemonfiber looking
    after, in words, with the start that keeps it. Absent where it leaves nothing out, and
    for every other action.
    """
    networks_created: typing.NotRequired[list[str]]
    """Every network of the project the engine held none of, by the engine's name: created
    before a start, or named and left uncreated by a rehearsal. Empty for every other
    action.
    """
    networks_recreated: typing.NotRequired[list[str]]
    """Every network of the project the engine held in another shape than the project
    gives it, by the engine's name: taken away and created again before a start, with
    every service on it, or named and left by a rehearsal. Empty for every other action.
    """
    offer: typing.NotRequired[str | None]
    """The offer a restart answers: the services it would restart, named so that a
    restart carrying it back is carried out against those services or refused.
    Absent for every other action.
    """
    outside_fence: typing.NotRequired[list[str]]
    """Each running service the project places behind a fence that this act left running
    outside it, since it does not reach the service or holds it back. Empty for every
    action but a start and a restart, and on a rehearsal.
    """
    passing: typing.NotRequired[str | None]
    """Why the pass service is left out of the project a start writes, where the stream
    guard is filled and it is. Absent for every other action.
    """
    plan: Plan
    """What the named forms came to: the profiles, the services they hold, and
    what the configuration left out.

    The resolved plan itself rather than a copy of its parts, because it is
    stated to the operator before the command runs and read out of the
    report afterwards — two accounts of one run, and a second shape for it
    would be a way for them to differ.
    """
    port_conflicts: typing.NotRequired[list[ConflictReport]]
    """Host ports this start wants that another Compose project on this machine
    already answers on, each named on both sides.

    Empty for every action that starts nothing, and empty on a machine running one
    stack. Reported rather than refused: a port somebody deliberately shares is
    their business, and the start goes ahead — what this changes is whether an
    operator meeting a bind failure knows who is holding the port.
    """
    proved: typing.NotRequired[list[PluginProving]]
    """Each proof owed a service it started, with what asking it came to; on a rehearsal,
    each it would ask, with nothing.
    """
    rehearsed: bool
    """Whether this was a rehearsal."""
    rendering: typing.NotRequired[str | None]
    """Why the group owning the render devices of the engine's host was not asked or not
    kept, where a service takes `render` and it was not. Absent for every other action.
    """
    restarts: list[str]
    """Each running service of another part that a start taking every install in
    [`Self::installing`] stops and starts again, by its id: counted in [`Self::offer`].
    Empty where nothing is offered, and on a first start, where nothing runs yet.
    """
    secured: typing.NotRequired[str | None]
    """What asking the egress guard to hold its control server to the credential its
    adapter was handed came to, where it was more than held at once: the guard
    restarted to take it up, or why it did not. Absent where it held it at once or no
    guard speaks its contract.
    """
    services: list[Service]
    """What each service ended up doing, where the action waited to find out, or
    where a start did not complete, read once when it ended.

    Empty for actions that do not wait. Stopping is finished when Compose
    says it is, and surveying afterwards would only report the absence it
    was asked to produce. A start that failed is not waited on, and names every
    service it addressed and those they depend on as the engine had them then.
    """
    stack_edits: list[StackEdit]
    """Stack files the operator has edited, left as they set them rather than
    overwritten with lemonfiber's own. Empty in the ordinary case; a named entry
    warns that an upgrade would change a file they changed, and shows the diff.
    """
    status: typing.NotRequired[int | None]
    """The exit status, absent for a rehearsal or a signalled process."""
    still_going: typing.NotRequired[list[StillGoing]]
    """Each run of a service on its schedule that went on after this stopped what it reaches:
    it ends by itself, so it is no failure of the stop, and not everything is stopped
    until it does. Empty for an action that stops nothing, and on a rehearsal.
    """
    stopped: typing.NotRequired[list[str]]
    """Every service it started that was stopped again because a proof owed it did not
    hold.
    """
    swept: typing.NotRequired[list[str]]
    """Every network the engine holds for the project that the project no longer
    declares, by the engine's name: disconnected and taken away before a start, or
    named and left by a rehearsal. Empty for every other action.
    """
    switched: typing.NotRequired[Switched | None]
    """What narrowing moved, where the command was a switch. Absent for every
    other action, which is what tells a reader that nothing was left running
    on purpose.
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
    unegressed: typing.NotRequired[list[str]]
    """Each service declaring egress a start holds back because no egress can be written
    for it, in words naming it and why. Empty for every other action.
    """
    unfenced: typing.NotRequired[list[str]]
    """Each fenced service a start holds back because no fence can be written for it, in
    words naming it and why. Empty for every other action.
    """
    unrendered: typing.NotRequired[list[str]]
    """Each service taking `render` a start writes without the host's render devices, in
    words naming it. Empty for every other action.
    """
    unsettled: typing.NotRequired[list[Unsettled]]
    """Each step after the act that did not come through, with why and what to do about it. The
    act held and is not undone for it. Absent where every such step came through, where the
    act owed none, and on a rehearsal.
    """
    unstopped: typing.NotRequired[list[Unstopped]]
    """Every service it started that a claim or a proof did not hold for and that could
    not be stopped again, each with why.
    """
    unvetted: typing.NotRequired[Unvetted | None]
    """The operator's overlay and every service it changes, where there is one: merged
    over the project this run starts, and held to nothing lemonfiber vets.
    """
    unwatched: typing.NotRequired[str | None]
    """What it means for the household that this start takes the pass service's container
    away, or on a rehearsal would, because the project no longer runs one: in words, with
    why. Absent for every other action.
    """
    waiting: typing.NotRequired[list[Waiting]]
    """Each service a start holds back until the operator gives what it needs to start, and
    each held back with one, with everything it waits for and never a value: neither
    started nor waited on, and not among the services. Empty for every other action.
    """
    watched: typing.NotRequired[str | None]
    """What holding the outside watcher to the stack's monitors came to, where it was
    more than held already: given them, or why not. Absent where it already held them
    or nothing fills `status.watch`.
    """


class Switched(typing.TypedDict):
    """What narrowing the active set moved.

    Three lists rather than a before and an after, because the operator's question
    is not \"what is running now\" — they can ask that — but \"what did that do\". The
    middle list is the one that makes the verb worth having: it is the promise that
    a download in flight was not interrupted to change the shape of the stack
    around it.
    """

    kept: list[str]
    """Left running: the new closure holds them too, so nothing here asked them to
    stop. Not a promise that nothing touched them — Compose recreates a container
    whose configuration changed — but a promise that narrowing did not.
    """
    started: list[str]
    """Started, because the new closure holds them and they were not up."""
    stop_command: typing.NotRequired[list[str] | None]
    """The exact Compose invocation that stopped what fell outside, so a switch is
    no more a matter of trust than any other action. Absent where nothing had
    to stop.
    """
    stopped: list[str]
    """Stopped, because the new closure does not hold them."""


__all__ = [
    "Down",
    "Fell",
    "LeftOver",
    "LifecycleEnvelope",
    "LifecycleReport",
    "Switched",
]
