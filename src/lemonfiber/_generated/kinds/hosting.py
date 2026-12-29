# Copyright (c) 2026 NightWorksIO
"""The `hosting` envelope, and the shapes only `hosting` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.instant import Instant


class Changed(typing.TypedDict):
    """What one run of this command did to the machine."""

    forms: typing.NotRequired[list[str] | None]
    """The forms the guard on the data location guards from now on; none for every other
    command, and where it was taken back.
    """
    forms_before: typing.NotRequired[list[str] | None]
    """The forms it guarded before, where it was installed already."""
    installed: bool
    """Whether it installed it, rather than took it back."""
    name: str
    """The command it acted on."""
    rehearsed: bool
    """Whether this was a rehearsal, in which case nothing above happened."""
    started: bool
    """Whether it started the command, which only installing does."""
    touched: list[str]
    """Everything it wrote or removed, so nothing goes unnamed in either direction."""


class HostedCommand(typing.TypedDict):
    """One long-running command, and what stands between it and this machine."""

    command: str
    """How it is typed in a terminal, which is what hosting installs."""
    definition: typing.NotRequired[str | None]
    """The service definition installed for it, where there is one."""
    forms: typing.NotRequired[list[str] | None]
    """The forms the installed guard on the data location guards; none for every other
    command, and where the guard is not installed.
    """
    guarantees: str
    """What it does for as long as it runs, in one sentence."""
    missing: typing.NotRequired[str | None]
    """The program the definition names, where nothing is there any more."""
    name: str
    """lemonfiber's own name for it."""
    output: typing.NotRequired[str | None]
    """Where a hosted run writes the words it would have said on a terminal."""
    runs: typing.NotRequired[str | None]
    """The whole command line that definition runs."""
    standing: Hosting
    """What stands between it and the machine."""
    takes_forms: bool
    """Whether it is installed with the forms it is to watch over, whether or not it is
    installed now.
    """
    wakes: typing.NotRequired[HostedWakes | None]
    """How it wakes, for an installed command that wakes on a rhythm."""


class HostedWakes(typing.TypedDict):
    """How an installed command that wakes on a rhythm has been waking."""

    every_s: int
    """The seconds between its wakes."""
    grace_s: int
    """The seconds past them this machine is awake before it is late."""
    last_completed: typing.NotRequired[Instant | None]
    """When it last completed a wake, in seconds since the Unix epoch and to within five
    minutes, where it ever has.
    """
    missed: typing.NotRequired[MissedWake | None]
    """Its last wake that came to nothing, where none completed since."""
    started: typing.NotRequired[Instant | None]
    """When the run going on now began, in seconds since the Unix epoch, where it kept that."""
    state: WakesState
    """Whether it wakes on time."""


type Hosting = typing.Literal[
    "not-hosted", "hosted", "installed-unverified", "stopped", "orphaned", "unsupported"
]
"""What stands between one long-running command and the machine.

Written with hyphens because these are the words the operator reads and the
requirement names, and a reading that spelled them differently would be a
second vocabulary for one set of facts.
"""


class HostingEnvelope(typing.TypedDict):
    """The envelope carrying `hosting`."""

    api_version: int
    data: HostingReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["hosting"]


class HostingReport(typing.TypedDict):
    """What this machine keeps running on lemonfiber's behalf.

    Defaultable so a test can read one out of a `Result` without a branch it can
    never take: a closure standing in for the impossible arm is a region no
    passing run enters, and the coverage gate counts those.
    """

    caveat: typing.NotRequired[str | None]
    """What is true of this manager and worth knowing before it is relied on."""
    changed: typing.NotRequired[Changed | None]
    """What this run changed, where it was asked to change something."""
    commands: list[HostedCommand]
    """Every long-running command there is, hosted or not."""
    instruction: typing.NotRequired[str | None]
    """What to do instead, where lemonfiber cannot configure this platform."""
    manager: Manager
    """The service manager this platform has, or the absence of one."""
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """


type Manager = typing.Literal["launchd", "systemd", "task-scheduler", "unsupported"]
"""The service manager a machine has, or the absence of one lemonfiber configures.

The absence is the default, because a machine nobody has told is a machine
nothing is known about, and guessing at a manager is how a report comes to
claim a platform it never asked.
"""


class MissedWake(typing.TypedDict):
    """A wake that came to nothing."""

    at: Instant
    """When it did, in seconds since the Unix epoch."""
    why: str
    """Why, in the stack's words."""


type WakesState = typing.Literal["on-time", "late", "unknown"]
"""Whether a hosted command wakes on time."""


__all__ = [
    "Changed",
    "HostedCommand",
    "HostedWakes",
    "Hosting",
    "HostingEnvelope",
    "HostingReport",
    "Manager",
    "MissedWake",
    "WakesState",
]
