# Copyright (c) 2026 NightWorksIO
"""The `reset` envelope, and the shapes only `reset` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.seed_severity import Wiring
from ..shared.stack_edit import StackEdit
from ..shared.stack_move_taken import StackMoveTaken
from ..shared.unsettled import Unsettled
from ..shared.unstopped import Unstopped


class ResetEnvelope(typing.TypedDict):
    """The envelope carrying `reset`."""

    api_version: int
    data: ResetReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["reset"]


class ResetReport(typing.TypedDict):
    """What a full reset did, or — until it is confirmed — would do: the operator edits it
    reverts back to lemonfiber's own state, and whether it was carried out or only shown.
    """

    confirmed: bool
    """Whether the reset was carried out, or only previewed pending confirmation."""
    guards: typing.NotRequired[list[StackMoveTaken]]
    """Each of lemonfiber's own guards this act moved onto its plugin after its own
    change, or on a reading would move, for good and with no yes of its own; one it
    could not move stays on offer and says why.
    """
    not_put_back: typing.NotRequired[list[Wiring]]
    """Each connection the reset could not put back, and how it stands: a part it could not
    claim back, which a confirmed reset stops again with each service started with it, a
    part whose adapter does not offer to say who holds it, and a service a claim started
    again beside which a sibling the one gate holds was left as it is.
    """
    offer: str
    """The name of this reading, which the reset takes as its yes."""
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done.

    Said in a field of its own so that a rehearsal is never told from the real run by
    its wording alone.
    """
    reverted: list[StackEdit]
    """The operator's edits that were reverted — or, unconfirmed, that a reset would
    revert — each with the diff of what is lost against what lemonfiber restores.
    """
    reverted_connections: list[str]
    """The service connections whose drifted value was reverted to lemonfiber's — or,
    unconfirmed, would be — each named as it reads in a seed report.
    """
    unsettled: typing.NotRequired[list[Unsettled]]
    """Each step after the act that did not come through, with why and what to do about it. The
    act held and is not undone for it. Absent where every such step came through, where the
    act owed none, and on a rehearsal.
    """
    unstopped: typing.NotRequired[list[Unstopped]]
    """Each service a stop of a part the reset could not claim back left running, with why;
    none where every such part was stopped.
    """
    watched: typing.NotRequired[str | None]
    """What is said of each monitor the outside watcher lost to the act, its history with it,
    or would lose on a reading, or why it kept one back. Absent where it lost none.
    """


__all__ = [
    "ResetEnvelope",
    "ResetReport",
]
