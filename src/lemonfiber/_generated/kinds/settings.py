# Copyright (c) 2026 NightWorksIO
"""The `settings` envelope, and the shapes only `settings` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.choosable import Choosable
from ..shared.plugin_proving import PluginProving
from ..shared.seed_severity import Wiring
from ..shared.stack_move_taken import StackMoveTaken
from ..shared.unchecked import Unchecked
from ..shared.unsettled import Unsettled
from ..shared.unstopped import Unstopped
from ..shared.unvetted import Unvetted
from ..shared.waiting import Waiting


type Owner = OwnerCore | OwnerNamespace
"""Whose a setting or a secret is."""


class OwnerCore(typing.TypedDict):
    """The core's."""

    of: typing.Literal["core"]


class OwnerNamespace(typing.TypedDict):
    """A plugin's, or a stack service's, by its namespace."""

    namespace: str
    """The namespace."""
    of: typing.Literal["namespace"]


class Reader(typing.TypedDict):
    """One service reading a setting or a secret."""

    default: typing.NotRequired[str | None]
    """What the service's manifest declares while no value is recorded."""
    met: bool
    """Whether those settings hold what it needs now."""
    needs: dict[str, list[str]]
    """The values of other settings under which the variable is written: each setting
    with the values it has to hold one of.
    """
    service: str
    """The service."""
    variable: str
    """The variable it is read into, `schedule` where the setting names when the service
    runs, or `egress` where it opens hosts outside the machine to the service.
    """


class ReaderDefault(typing.TypedDict):
    """One reader's own default for a setting."""

    default: typing.NotRequired[str | None]
    """What its manifest declares while no value is recorded, where it declares one."""
    met: bool
    """Whether the settings it needs hold what it needs, so the variable is written."""
    service: str
    """The service."""
    variable: str
    """The variable it is read into."""


class SecretEntered(typing.TypedDict):
    """A secret the operator entered for a service waiting for it, never with its value."""

    claimed: typing.NotRequired[list[Wiring]]
    """Each claim the first start of a service it starts asked, as a seed reports one: a
    part somebody else holds reads as refused and was left running. On a rehearsal, each
    claim it would ask.
    """
    deferred: typing.NotRequired[list[str]]
    """Every service held back that it releases while no running form holds it, which the
    next start of a form holding it starts.
    """
    held: bool
    """Whether a value is held now: false only on a rehearsal, which keeps nothing."""
    proved: list[PluginProving]
    """Each proof owed a service it starts, with what asking it came to."""
    restarts: list[str]
    """Every running service that reads it, restarted to read it."""
    secret: str
    """The secret, as the settings read names it."""
    starts: list[str]
    """Every service held back that it starts, having given the last thing it waited for."""
    stopped: list[str]
    """Every service it started that was stopped again because a proof owed it did not
    hold.
    """
    unasked: typing.NotRequired[str | None]
    """Why the proofs owed the services it started could not be asked, or what they came to
    could not be kept, where it could not.
    """
    unchecked: typing.NotRequired[list[Unchecked]]
    """Each part lemonfiber's record says it holds that its start left running, since who
    holds it could not be checked, with the adapter asked and why.
    """
    unrestarted: typing.NotRequired[str | None]
    """Why the services it restarts or starts were not, or could not be on a reading that
    writes nothing, where that is so.
    """
    unstopped: list[Unstopped]
    """Every service it started that a proof owed it did not hold for and that could not
    be stopped again, each with why.
    """
    whose: Owner
    """Whose it is."""


type SecretFrom = typing.Literal["operator", "recipe", "granted", "minted"]
"""Where a secret's value came from."""


class SettingChange(typing.TypedDict):
    """A change to one or more settings, made in one act."""

    agreement: str
    """What this reading names itself, part by part."""
    applied: bool
    """Whether it was written."""
    claimed: typing.NotRequired[list[Wiring]]
    """Each claim the first start of a service it starts asked, as a seed reports one: a
    part somebody else holds reads as refused and was left running. On a rehearsal, each
    claim it would ask.
    """
    deferred: typing.NotRequired[list[str]]
    """Every service held back that the change releases while no running form holds it,
    which the next start of a form holding it starts.
    """
    proved: list[PluginProving]
    """Each proof owed a service it starts, with what asking it came to."""
    regenerates: list[str]
    """Every service whose entry the change regenerates."""
    restarts: list[str]
    """Every running service the change restarts."""
    settings: list[SettingMove]
    """Each setting the act moves, in name order."""
    starts: list[str]
    """Every service held back that the change starts, having given the last thing it
    waited for.
    """
    stopped: list[str]
    """Every service it started that was stopped again because a proof owed it did not
    hold.
    """
    unasked: typing.NotRequired[str | None]
    """Why the proofs owed the services it started could not be asked, or what they came to
    could not be kept, where it could not.
    """
    unchecked: typing.NotRequired[list[Unchecked]]
    """Each part lemonfiber's record says it holds that its start left running, since who
    holds it could not be checked, with the adapter asked and why.
    """
    unrestarted: typing.NotRequired[str | None]
    """Why the services it restarts were not restarted, or could not be on a reading that
    writes nothing, where that is so.
    """
    unstopped: list[Unstopped]
    """Every service it started that a proof owed it did not hold for and that could not
    be stopped again, each with why.
    """
    waiting: list[Waiting]
    """The services held back once the change is made, each with what it waits for."""


type SettingDefault = (
    SettingDefaultCore | SettingDefaultDeclared | SettingDefaultPerReader | SettingDefaultNone
)
"""What a setting falls back to while it holds no operator value."""


class SettingDefaultCore(typing.TypedDict):
    """One of the core's own settings, with what the core reads while none is recorded."""

    of: typing.Literal["core"]
    value: str
    """The value."""


class SettingDefaultDeclared(typing.TypedDict):
    """The one default every reader whose `needs` are met declares. Empty is empty by
    default.
    """

    of: typing.Literal["declared"]
    value: str
    """The value."""


class SettingDefaultNone(typing.TypedDict):
    """Nothing declares one, so nothing is written for it."""

    of: typing.Literal["none"]


class SettingDefaultPerReader(typing.TypedDict):
    """Each reader's own, where the readers whose `needs` are met declare different ones."""

    of: typing.Literal["per-reader"]
    readers: list[ReaderDefault]
    """Every reader, those whose `needs` are unmet included."""


class SettingMove(typing.TypedDict):
    """One setting a change moves."""

    consequence: typing.NotRequired[str | None]
    """What moving it costs, where it costs anything."""
    default: SettingDefault
    """What it falls back to while it holds no operator value, read with the change in
    place.
    """
    setting: str
    """The setting."""
    value: typing.NotRequired[str | None]
    """What it is to hold, or nothing where it is cleared."""
    was: typing.NotRequired[str | None]
    """What it holds now."""


class SettingRead(typing.TypedDict):
    """One setting."""

    choices: typing.NotRequired[list[Choosable] | None]
    """Every value it accepts, where its manifest declares them."""
    default: typing.NotRequired[str | None]
    """What the core reads while no value is recorded, for one of the core's own settings
    that holds anything then; a service's setting has its manifest's on each reader.
    """
    description: typing.NotRequired[str | None]
    """What it is for, where its manifest, or the core for one of its own, says."""
    environment: typing.NotRequired[str | None]
    """The environment file's key it is held under, where it is held there."""
    name: str
    """Its name."""
    note: typing.NotRequired[str | None]
    """What the value recorded has its readers do, where that is worth saying: answer at any
    address, or leave out an entry they cannot read.
    """
    readers: list[Reader]
    """Each service that reads it."""
    value: typing.NotRequired[str | None]
    """The operator's value, where one is recorded."""
    whose: Owner
    """Whose it is."""


class SettingsEnvelope(typing.TypedDict):
    """The envelope carrying `settings`."""

    api_version: int
    data: SettingsReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["settings"]


class SettingsReport(typing.TypedDict):
    """Every setting and secret the stack's services read, and what changing a setting came to."""

    change: typing.NotRequired[SettingChange | None]
    """The change asked for, where one was."""
    entered: typing.NotRequired[SecretEntered | None]
    """The secret the operator entered, where this answers one entered, never with its
    value.
    """
    guards: typing.NotRequired[list[StackMoveTaken]]
    """Each of lemonfiber's own guards this act moved onto its plugin after its own
    change, or on a reading would move, for good and with no yes of its own; one it
    could not move stays on offer and says why.
    """
    rehearsed: bool
    """Whether this was a rehearsal."""
    secrets: list[SecretRead]
    """Every secret a service's environment names, in name order, never with its value."""
    settings: list[SettingRead]
    """Every setting, in name order."""
    unsettled: typing.NotRequired[list[Unsettled]]
    """Each step after the act that did not come through, with why and what to do about it. The
    act held and is not undone for it. Absent where every such step came through, where the
    act owed none, and on a rehearsal.
    """
    unvetted: typing.NotRequired[Unvetted | None]
    """The operator's overlay and every service it changes, where there is one: merged
    over the project this run would start, and held to nothing lemonfiber vets.
    """
    waiting: list[Waiting]
    """The services held back until the operator gives what they need to start, each
    with what it waits for, as status names them.
    """
    watched: typing.NotRequired[str | None]
    """What is said of each monitor the outside watcher lost to the act, its history with it,
    or would lose on a reading, or why it kept one back. Absent where it lost none.
    """


SecretRead = typing.TypedDict(
    "SecretRead",
    {
        "from": typing.NotRequired[SecretFrom | None],
        "held": bool,
        "name": str,
        "readers": list[Reader],
        "whose": Owner,
    },
)
"""One secret, without its value."""


__all__ = [
    "Owner",
    "OwnerCore",
    "OwnerNamespace",
    "Reader",
    "ReaderDefault",
    "SecretEntered",
    "SecretFrom",
    "SecretRead",
    "SettingChange",
    "SettingDefault",
    "SettingDefaultCore",
    "SettingDefaultDeclared",
    "SettingDefaultNone",
    "SettingDefaultPerReader",
    "SettingMove",
    "SettingRead",
    "SettingsEnvelope",
    "SettingsReport",
]
