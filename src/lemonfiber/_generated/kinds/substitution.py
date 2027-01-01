# Copyright (c) 2026 NightWorksIO
"""The `substitution` envelope, and the shapes only `substitution` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.created_again import CreatedAgain
from ..shared.credential_grant_ended import CredentialGrantEnded
from ..shared.stack_move_taken import StackMoveTaken
from ..shared.substitution_unran import SubstitutionUnran
from ..shared.unfilled import Unfilled
from ..shared.unsettled import Unsettled
from ..shared.unvetted import Unvetted


class Along(typing.TypedDict):
    """A capability the service chosen fills as well, in the same act."""

    called: str
    """What people call the service that fills it from then on."""
    capability: str
    """The capability that goes along with the one chosen for."""
    was: typing.NotRequired[str | None]
    """What fills it now, where one service does."""


class LeftBehind(typing.TypedDict):
    """One kind of thing the part a substitution stops holds, and the replacement does not
    receive.
    """

    capability: str
    """The capability whose contract declares it held."""
    kind: str
    """The kind, by its stable id."""
    said: str
    """The words the rehearsal names it in."""


class Substitution(typing.TypedDict):
    """One service standing in for another, worked out before anything is written."""

    along: list[Along]
    """Each capability `now` fills from then on as well, in the same act."""
    asked_by: list[str]
    """Every service that asks for it, so the reach of the change is visible."""
    capability: str
    """The capability whose filler changes."""
    leaves_behind: list[LeftBehind]
    """Each kind of thing the part it stops holds that its replacement is not carried,
    read from what each contract declares its filler holds.
    """
    leaves_unfilled: list[Unfilled]
    """What this would leave with nothing filling it, each naming what asked.

    The one thing an operator cannot find out afterwards. A service filling two
    capabilities is replaced for one of them, and the other stops being filled —
    which is a working stack becoming a broken one, on a change that reads as
    swapping like for like.
    """
    now: str
    """What would fill it."""
    setting: str
    """The setting the change writes."""
    starts: list[str]
    """Each part the change brings back to its form, started again."""
    starts_called: list[str]
    """What people call the parts the change starts again, each once whatever it is made of."""
    stops: list[str]
    """Each part the change takes out of its form, stopped with its configuration and
    data kept where they are.
    """
    stops_called: list[str]
    """What people call the parts the change stops, each once whatever it is made of."""
    was: typing.NotRequired[str | None]
    """What fills it now, where anything does."""
    why: typing.NotRequired[str | None]
    """What the operator said about the choice, where they said anything.

    Read back as the choice's own `why` wherever the choice is read, and absent
    where nothing was said: nothing supplies a reason on the operator's behalf.
    """


class SubstitutionEnvelope(typing.TypedDict):
    """The envelope carrying `substitution`."""

    api_version: int
    data: SubstitutionReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["substitution"]


class SubstitutionReport(typing.TypedDict):
    """What substituting one service for another would come to."""

    agreement: str
    """What this reading names itself, so a choice answering it can say which reading
    it answered.

    Named part by part — the choice itself, what fills the capability now, what asks
    for it, and what the change would leave unfilled — so a choice refused because the
    wiring moved is told which of those moved.
    """
    applied: bool
    """Whether it was written, or only worked out.

    A run that only says what it would do writes nothing and reports the same
    answer, so the two are told apart here rather than by the caller remembering
    which flags it passed.
    """
    created_again: typing.NotRequired[list[CreatedAgain]]
    """Each stopped part the change starts whose container is created again first, because a
    network of the project it was on is gone or was made anew, or on a reading would be:
    what it keeps in its volumes stays.
    """
    ended: typing.NotRequired[list[CredentialGrantEnded]]
    """Every grant to a third-party plugin of the credential of a service the change passes
    over, ended by it or on a reading that it would end; each says the plugin may still
    hold the credential.
    """
    guards: typing.NotRequired[list[StackMoveTaken]]
    """Each of lemonfiber's own guards this act moved onto its plugin after its own
    change, or on a reading would move, for good and with no yes of its own; one it
    could not move stays on offer and says why.
    """
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """
    restarts: typing.NotRequired[list[str]]
    """Each other running service the change stops and starts again, or on a reading would: one
    whose entry or network it moves, and one inside the network of such a service.
    """
    signing_in: typing.NotRequired[str | None]
    """What the choice means for inviting and for who signs in now, where the household
    would watch from a media server that holds none of the accounts lemonfiber makes.
    """
    substitution: Substitution
    """The change itself, and what it would leave with nothing filling it."""
    unran: typing.NotRequired[list[SubstitutionUnran]]
    """Each part the change was to stop or start and could not, and each service it
    brought up that did not become healthy or answer, with why.
    """
    unsettled: typing.NotRequired[list[Unsettled]]
    """Each step after the act that did not come through, with why and what to do about it. The
    act held and is not undone for it. Absent where every such step came through, where the
    act owed none, and on a rehearsal.
    """
    unvetted: typing.NotRequired[Unvetted | None]
    """The operator's overlay and every service it changes, where there is one: merged
    over the project this choice would write, and held to nothing lemonfiber vets.
    """
    watched: typing.NotRequired[str | None]
    """What is said of each monitor the outside watcher lost to the act, its history with it,
    or would lose on a reading, or why it kept one back. Absent where it lost none.
    """


__all__ = [
    "Along",
    "LeftBehind",
    "Substitution",
    "SubstitutionEnvelope",
    "SubstitutionReport",
]
