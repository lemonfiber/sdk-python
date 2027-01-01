# Copyright (c) 2026 NightWorksIO
"""The `status` envelope, and the shapes only `status` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.condition import Condition
from ..shared.filtered import Filtered
from ..shared.freshness import Volume
from ..shared.plugin_mark import PluginMark, PluginNonconforming
from ..shared.run_health import ScheduledService
from ..shared.service import Service, ServiceState
from ..shared.waiting import Waiting


type Awaiting = typing.Literal["downloads", "images"]
"""What an operation with no bound on it is waiting for.

A case rather than a sentence, so what an operation is waiting for is a value
something can be asked about. The words are built from it in one place below;
a phrase carried here instead would be a phrase every later surface had to
parse back into the fact it came from.
"""


class Disturbances(typing.TypedDict):
    """What acting on this stack would take away, one answer per way of acting.

    Named by the situation rather than by the verb, because the verb has two
    spellings: the command line stops named services with `stop` and the HTTP
    surface spells that same operation `down`. These bytes are what both surfaces
    answer with, so a table keyed by verb would be right for one caller and wrong
    for the other. A field each caller maps its own word onto is right for both.

    Carried on the status reading because a surface deciding whether to stop
    something has already read that, and because none of these lengths depends on
    what the stack is currently doing — they are the clocks the run is held to,
    which is a property of the configuration. A second read to learn a length is
    a read a surface would skip, and then it would estimate.
    """

    fetching: TakesAway
    """Fetching a form's images."""
    restarting: TakesAway
    """Restarting services."""
    starting: TakesAway
    """Bringing services up, whether a whole form or named services inside one."""
    stopping: TakesAway
    """Taking services down, interrupting anything still arriving."""
    stopping_after_downloads: TakesAway
    """Taking the stack down once everything still arriving has landed.

    Whole forms only: stopping named services has no such wait to ask for,
    and a caller that asks for both at once is refused.
    """
    switching: TakesAway
    """Changing the running set, which stops whatever falls outside the new one."""


class StatusEnvelope(typing.TypedDict):
    """The envelope carrying `status`."""

    api_version: int
    data: StatusReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["status"]


class StatusReport(typing.TypedDict):
    """What each service is doing, and what that adds up to."""

    active_forms: list[str]
    """The forms the running services are up for, in the order the stack declares them.

    Read from the whole stack whichever forms were asked about. A form counts while
    every service it holds has been started and none has been stopped, and one
    wholly inside a broader form that counts is left out. Each service names the ones
    it is running for.
    """
    condition: Condition
    """What the services amount to, as one word.

    For the whole stack, counted over what the active forms hold and whatever else
    is there, so a stack running part of itself on purpose reads as active. With no
    form up, and for the forms asked about, counted over every service listed.
    """
    disturbs: Disturbances
    """How long each way of acting on these services takes them away for.

    Here so that a surface can say it before it asks the operator to confirm,
    which is the only moment saying it is any use.
    """
    filtered: list[Filtered]
    """What those forms left out for want of a configured provider, service by service.

    Beside the services rather than among them: a service filtered out is the
    configuration being honoured, not a service that did not start.
    """
    forms: list[str]
    """The forms asked about; empty means the whole stack was."""
    low: typing.NotRequired[list[Volume]]
    """Each disk that is low, fullest first: the films', and the one the services keep their
    configuration and databases on. One disk holding both is in it once.
    """
    marked: list[PluginMark]
    """Each mark a proof owed a service that did not hold left on it, those left running
    first: whether the service was stopped again or left running and why, with each
    such proof and what it came to.

    Beside the services, as what waits is, because a service stopped again may have no
    container to be listed by.
    """
    nonconforming: typing.NotRequired[list[PluginNonconforming]]
    """Each capability a plugin is asked nothing of, since it answered outside that contract,
    until a proof it passes clears it.
    """
    scheduled: list[ScheduledService]
    """Each run-and-exit service, with how its last run ended.

    Apart from the services, which are kept running: one of these has a container
    only while a run of it is going, and its health is the exit of its last run.
    """
    services: list[Service]
    """Each service, worst first.

    A service the active forms filtered out is listed only while it is there; one
    that is not is in `filtered` and nowhere else.
    """
    undeclared: list[Undeclared]
    """The containers running under this project that the stack never declared.

    Kept apart from the services rather than mixed in with them, because what is
    known about each is different: a service has a profile, a criticality and a
    description, and one of these has a name and a state and nothing else. Shown
    all the same — something running under this project's name that lemonfiber did
    not put there is the operator's business whether or not lemonfiber understands
    it.
    """
    waiting: list[Waiting]
    """The services held back until the operator gives what they need to start, each
    with what it waits for and never a value.

    Beside the services, as what was filtered is: one that is not there is listed
    here and nowhere else, because it is waiting rather than failing to start.
    """


type TakesAway = TakesAwayBounded | TakesAwayOpenEnded
"""How long one way of acting on the stack takes something away for.

Two cases rather than a length and a flag, because *no bound* is not a long
bound and a surface offered a number plus a \"really, though?\" beside it will
show the number. A reader that handles both arms has said both things; one
that handles only the first does not compile.
"""


class TakesAwayBounded(typing.TypedDict):
    """It ends, and this is the longest the run is held to."""

    bound: typing.Literal["bounded"]
    seconds: int
    """The length, in seconds.

    Seconds rather than the engine's own duration shape, because every
    caller of this turns it into a sentence and none of them wants
    nanoseconds to do it.
    """


class TakesAwayOpenEnded(typing.TypedDict):
    """Nothing bounds it, and this is what it is waiting for."""

    bound: typing.Literal["open-ended"]
    until: Awaiting
    """What has to happen before it ends."""


class Undeclared(typing.TypedDict):
    """A container running under this project that the stack description never declared.

    Its own type rather than a [`Service`] with the fields left blank. A service
    carries a profile and a criticality, and there is no honest value for either here:
    filling them in would have lemonfiber asserting how much something matters when
    the only thing it knows about it is that it exists.
    """

    describes: str
    """What it does for the operator — which is exactly what is not known."""
    id: str
    """The Compose service name the engine reports it under."""
    state: ServiceState
    """What it is doing, read the same way a declared service's state is."""


__all__ = [
    "Awaiting",
    "Disturbances",
    "StatusEnvelope",
    "StatusReport",
    "TakesAway",
    "TakesAwayBounded",
    "TakesAwayOpenEnded",
    "Undeclared",
]
