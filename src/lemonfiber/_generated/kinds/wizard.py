# Copyright (c) 2026 NightWorksIO
"""The `wizard` envelope, and the shapes only `wizard` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.choosable import Choosable
from ..shared.set_up import SetUp
from ..shared.setting_report import SettingReport, Validation


type GuardQuestion = GuardQuestionChoice | GuardQuestionValue | GuardQuestionSecret
"""One question the VPN step asks of the service filling `network.egress-guard`.

Asked in order. A choice offers only the values whose needs the answers before it
meet, and a value or a secret is asked only where its own needs are met.
"""


class GuardQuestionChoice(typing.TypedDict):
    """One of a setting's values."""

    asks: typing.Literal["choice"]
    choices: list[Choosable]
    """Every value it accepts, each with what it is a choice under."""
    default: typing.NotRequired[str | None]
    """What it holds where it is left unanswered."""
    description: typing.NotRequired[str | None]
    """What it is for, where its manifest says."""
    setting: str
    """The setting."""


class GuardQuestionSecret(typing.TypedDict):
    """A secret, entered without being shown."""

    asks: typing.Literal["secret"]
    needs: dict[str, list[str]]
    """The values of settings under which it is asked."""
    secret: str
    """The name the secret store holds it under."""
    why: str
    """What holding it is for."""


class GuardQuestionValue(typing.TypedDict):
    """A setting's value, which only the operator holds."""

    asks: typing.Literal["value"]
    description: typing.NotRequired[str | None]
    """What it is for, where its manifest says."""
    needs: dict[str, list[str]]
    """The values of other settings under which it is asked."""
    setting: str
    """The setting."""


type Locale = str


type Phase = typing.Literal["in-progress", "reviewing", "applying", "applied"]
"""Where an in-flight or finished setup stands in its lifecycle.

The persisted marker a later run reads to tell answers still being gathered
from a half-written apply. Only these four are ever written: the two states a
run infers instead of storing — no setup at all, and an apply that stopped
mid-write — are read off the world rather than trusted from a file (see
[`Status`]).
"""


type Ran = bool
"""Whether a walk through setup was carried out or rehearsed, written as the bare
`true` or `false` every other report writes its `rehearsed` as.

Two words rather than a fourth switch on a report that already holds three, which
is a report somebody reads by remembering which `true` means what. On the wire it
is the same boolean every report carries, so a client reads one shape.
"""


class SetupHouse(typing.TypedDict):
    """Where the house is: the zone the stack runs in and the house's language and region."""

    locale: Locale
    """The house's language and region."""
    zone: Zone
    """The zone the stack runs in, which it writes as `TZ`."""


type StorageFinding = StorageFindingLinks | StorageFindingCopyOnly | StorageFindingUntested
"""What testing a data location for hardlinks found.

Tested on the location itself where it exists, and otherwise on the deepest parent
that does, which is named so that a result read off a parent is never shown as the
location's own.
"""


class StorageFindingCopyOnly(typing.TypedDict):
    """It works but cannot hardlink, so every import is a copy."""

    found: typing.Literal["copy-only"]
    limitation: typing.NotRequired[str | None]
    """The filesystem's reason, where it has one that can be named."""


class StorageFindingLinks(typing.TypedDict):
    """It hardlinks, so imports are instant and cost no extra disk."""

    found: typing.Literal["links"]
    inferred_from: typing.NotRequired[str | None]
    """The parent the test ran on, where the location did not exist yet."""


class StorageFindingUntested(typing.TypedDict):
    """It could not be tested, with the platform's words for why."""

    found: typing.Literal["untested"]
    reason: str
    """Why the test could not run."""


class WizardEnvelope(typing.TypedDict):
    """The envelope carrying `wizard`."""

    api_version: int
    data: WizardReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["wizard"]


class WizardReport(typing.TypedDict):
    """Where a setup run stands, and what it is still asking for.

    The answer to every step of setup driven from outside this process: a surface
    asks where the walk is, submits one answer, and is told where the walk is now.
    Nothing here is a copy of the wizard's own state — it is read off the wizard
    each time, so a surface cannot hold a stale one and act on it.

    **The answers themselves are never in it.** Setup gathers an indexer key and a
    provider password, and this report is one a script can log, so it says what was
    *decided* and never what was *entered* — the same line [`SetupReport`] holds.
    What will be written is in `plan`, with every credential withheld exactly as
    `config show` withholds one.
    """

    asks: bool
    """Whether that step asks a question, as opposed to only informing."""
    at: WizardStep
    """The step the operator is on."""
    guard: list[GuardQuestion]
    """What the VPN step asks of the egress guard where one carries the torrents, in the
    order it asks it: empty where nothing fills the guard or it asks nothing.
    """
    house: SetupHouse
    """The house's zone and locale: the ones the operator confirmed or gave, or the ones
    proposed from the host's where none are yet.
    """
    offered: bool
    """Whether this machine has setup left to do. False once configuration
    exists and nothing is part-way through, which is when a surface directs
    the operator to reconfiguration instead of asking the first question again.
    """
    phase: Phase
    """Where this run stands in its lifecycle. `applying` read back here means an
    apply stopped part-way, because an apply that is still running is one this
    answer is waiting on.
    """
    plan: list[SettingReport]
    """What applying will write, in the order it will be written, with any value
    nobody has argued for showing withheld.
    """
    proof: typing.NotRequired[Validation | None]
    """What proving the credential just given came to, where one was given.

    Setup tests an indexer key and a Usenet login against their live services as
    they are entered, and this is what the service answered — never what was
    entered. One the service refused, or that nothing answered for, is refused
    rather than kept, so a kept one was accepted. Absent for every other answer, and
    for a step that gave none.
    """
    ready_for_review: bool
    """Whether every applicable question is answered, so the plan can be applied."""
    rehearsed: Ran
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """
    setup: SetUp
    """Whether this stack is set up: a previous run left setup part-way, nothing is
    configured and no setup has begun, or it is configured.
    """
    storage: typing.NotRequired[StorageFinding | None]
    """What testing the data location just given found, where one was given.

    Absent for every other answer. A location that does not hardlink is still kept,
    because whether to use it anyway is the operator's to decide once they have read
    this.
    """
    unanswered: list[WizardStep]
    """Every question that applies on this machine and has no answer yet, in the
    order they are put.
    """
    written: list[str]
    """What an apply that stopped part-way had already written, each said plainly.

    The partial state a recovery is chosen about, so whoever chooses has seen it.
    Empty for every other phase, and empty too for an apply that stopped before
    it wrote anything.
    """


type WizardStep = typing.Literal[
    "welcome",
    "preflight",
    "prerequisites",
    "protocols",
    "vpn",
    "data-location",
    "credentials",
    "indexer-protocol",
    "provider",
    "service-user",
    "library",
    "household",
    "notifications",
    "autostart",
    "review",
]
"""A step of setup, in the order the operator meets it.

Some steps only inform (they detect and state, and the operator acknowledges);
others ask a question whose answer the wizard records. The apply-and-onward
steps — writing config, pulling images, wiring services — are not modelled
here yet: they arrive with the features they drive, and this machine covers
the read-only phase that precedes them.
"""


type Zone = str


__all__ = [
    "GuardQuestion",
    "GuardQuestionChoice",
    "GuardQuestionSecret",
    "GuardQuestionValue",
    "Locale",
    "Phase",
    "Ran",
    "SetupHouse",
    "StorageFinding",
    "StorageFindingCopyOnly",
    "StorageFindingLinks",
    "StorageFindingUntested",
    "WizardEnvelope",
    "WizardReport",
    "WizardStep",
    "Zone",
]
