# Copyright (c) 2026 NightWorksIO
"""The `invitation` envelope, and the shapes only `invitation` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from ..shared.instant import Instant
from ..shared.policy import Policy
from ..shared.unrated import Unrated


class Invitation(typing.TypedDict):
    """One invitation, as it was just made.

    Carries what the operator has to pass on and nothing else: a name to sign in with,
    the address to sign in at, the link the app opens, the address that declines it, and
    how long it stands. The address is the media server's, where a first password is set
    in a browser; the link sets it through the core instead.
    """

    address: str
    """The one address to send them.

    Where a *person* reaches the media server: built from what this machine is
    called on the network, not from either of the hosts the stack wires itself
    with — those resolve only on this machine or inside the stack, and an
    invitation carrying one sends somebody an address that cannot open.
    """
    applied: typing.NotRequired[InvitationApplied | None]
    """What this offer wrote on the account, where it wrote anything."""
    caution: typing.NotRequired[str | None]
    """What is worth knowing about the address itself, where anything is.

    An address that is a number is one a router can hand elsewhere, so a bookmark
    made from it stops working with nothing here having changed. Carried on the
    invitation because that is the copy somebody keeps.
    """
    code: typing.NotRequired[str | None]
    """The one-time code, answered only to the act that asked for one."""
    decline: typing.NotRequired[str | None]
    """Where they can decline it instead, where the stack runs the decline service.

    A page on the household's own network that refuses this invitation and nothing
    else, and switches the account made for it off. Its token is in this address
    alone: offering the same person again mints a new one, and the old address stops
    declining anything. Absent on a rehearsal, for somebody already in the household,
    and where the stack runs no decline service.
    The page behind `link` declines it too, and takes the place of this.
    """
    encrypted: typing.NotRequired[bool | None]
    """Whether what is typed on the link's page is encrypted on its way. Absent where there
    is no link.
    """
    hours: int
    """How many hours it stands before it is withdrawn.

    Counted from when it was *offered*, which for an account whose password was
    taken off is the moment of the reset rather than when the account was made.
    What happens at the end depends on the account: one nobody has been in is
    removed, and one somebody has is switched off and kept.
    """
    join: typing.NotRequired[str | None]
    """The link the companion app opens this invitation at, `lemonfiber://join` with the
    address, certificate fingerprint and identifier pairing names, the name to sign in
    as, when it lapses in seconds since the Unix epoch, and a claim token where there is
    an account to claim. Absent on a rehearsal, and where `unjoinable` says why.
    """
    link: typing.NotRequired[str | None]
    """The personal link: a page where they choose their password or decline. Whoever holds
    it can. Absent on a rehearsal, and for somebody already in the household.
    """
    link_until: typing.NotRequired[Instant | None]
    """When the link stops being good. Absent where there is none."""
    linked: Linked
    """Whether the request service knows about the household yet.

    Separate from `standing`, which is about the media-server account alone. The
    two can disagree — an account made while the request service was unreachable
    is `Made` and `NotYet` — and that disagreement is the state this reports.
    """
    name: str
    """The name they sign in as."""
    rehearsed: bool
    """Whether the account was made, or only described.

    A rehearsal can say the whole answer without writing any of it — the name is
    the one asked for, the address is the stack's, and what has run out has just
    been read — so the only thing separating it from the real run is this.
    """
    signed_out: list[ResetSignedOut]
    """After a reset, where the person was signed out and where not. Empty otherwise."""
    standing: InvitationStanding
    """What was found where this was going."""
    suspended: list[str]
    """Accounts somebody had been in, reset and not claimed again in time, switched off
    on the way past rather than removed.

    Kept because removing one takes what they watched with it. Switched off because
    an account with no password that anybody may still claim is the thing a window
    exists to close. Offering it again, or reissuing it, switches it back on. On a
    rehearsal these are the ones that *would* be switched off.
    """
    unjoinable: typing.NotRequired[str | None]
    """Why there is no join link, in words every surface can show. Absent where there is
    one, and on a rehearsal.
    """
    with_code: bool
    """Whether a one-time code was asked for."""
    withdrawn: list[str]
    """Invitations nobody claimed in time, removed on the way past.

    Reported rather than done quietly: an operator who invited somebody last
    week and hears nothing would otherwise have no way to learn the account is
    gone. On a rehearsal these are the ones that *would* be removed.
    """


class InvitationApplied(typing.TypedDict):
    """What an invitation wrote on the account, in the household's own words.

    **Said back so an absence later is explicable.** A member held to a rating who
    cannot find half the library is either this working or a defect, and an operator
    with nothing on record cannot tell which. So the limit, the libraries, what happened
    to content the media server has no rating for, and whether the request service was
    held to the same decision all travel back on the answer that applied them.

    Absent where the offer set nothing at all, which is not the same as an offer that
    set no restrictions: naming neither a library nor a limit is saying nothing about
    access, and nothing is what gets written.

    Serialised in the field names the household read uses for the same facts, rather
    than in the invitation's own spelling: one setting named two ways across two shapes
    is two shapes a client has to be told are about the same thing.
    """

    asking: typing.NotRequired[Policy | None]
    """What happens to what they ask for, in the words the household read gives a
    member's policy: `everything-waits` once the request service holds them.

    Absent where it does not hold them: no request service, or one that could not
    be reached.
    """
    filtering: str
    """What a limit here is, and what it is not.

    Carried on the answer rather than left to a document, because the reader who
    most needs it is the parent who has just set one.
    """
    libraries: list[str]
    """The libraries they may open, as the operator named them. Empty is every one."""
    limit: typing.NotRequired[str | None]
    """How far up the ratings they may watch, in the words and the certificates this
    media server names in the operator's own country. Absent where no limit was set.
    """
    requesting: Linked
    """Whether the request service was held to the same decision.

    The same three answers a link carries, and for the same reason: what somebody
    may *ask for* is a second service's business, and that service can be down while
    the media server is not. `NotTried` here is a service with no account for them
    yet — nothing to hold rather than a failure to hold something.

    On a rehearsal, what the run would do: `Made` where a request service is wired
    and can be asked, `NotTried` where there is none.
    """
    unrated: Unrated
    """What becomes of content the media server has no rating for.

    Held back by default on somebody being narrowed, because a rating limit cannot
    decide about a thing that carries no rating. The cost is real and is why this is
    reported rather than assumed: some legitimate content becomes invisible to them.
    """


class InvitationEnvelope(typing.TypedDict):
    """The envelope carrying `invitation`."""

    api_version: int
    data: Invitation
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["invitation"]


type InvitationStanding = typing.Literal["made", "waiting", "joined", "reset"]
"""What was found where the invitation was going.

Offering somebody an account twice is a thing operators do — they forget, or the
first message went unanswered — and it is not a mistake to be refused. Each of
these is an answer, and which one it is decides what there is to say rather than
whether anything worked.
"""


type Linked = typing.Literal["made", "not-yet", "not-tried"]
"""Whether the request service has been given an account for the household yet.

The account somebody watches with is made on the media server, and it stands on its
own from that moment — nothing has to be running for them to claim it. Being able
to *ask* for something is a second account, on a second service, and that service
can be down while the first is not.

So this is reported rather than made a condition of the invitation: an operator who
invites somebody during an outage has still invited them, and what they cannot do
yet is worth one line rather than a refusal.
"""


class ResetSignedOut(typing.TypedDict):
    """What a reset came to at one place somebody was signed in."""

    how: SignedOutHow
    """Whether they are signed out there."""
    place: SignedOutOf
    """Where."""
    said: str
    """The same in words every surface can show."""


type SignedOutHow = typing.Literal["signed-out", "still-signed-in", "not-known"]
"""Whether a reset signed somebody out of one place."""


type SignedOutOf = typing.Literal["media-server", "lemonfiber", "request-service"]
"""A place a reset signs somebody out of."""


__all__ = [
    "Invitation",
    "InvitationApplied",
    "InvitationEnvelope",
    "InvitationStanding",
    "Linked",
    "ResetSignedOut",
    "SignedOutHow",
    "SignedOutOf",
]
