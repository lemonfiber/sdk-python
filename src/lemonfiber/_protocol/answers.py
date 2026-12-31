# Copyright (c) 2026 NightWorksIO
"""What each answer that is a success comes to, or the refusal it is."""

import datetime as dt
import types
from http import HTTPStatus
from typing import TYPE_CHECKING, Final, cast

from lemonfiber._generated.routes import ROUTES
from lemonfiber._protocol.calls import declared_over
from lemonfiber._protocol.refusals import code_in, problem_in, refusal_of, sentence_in
from lemonfiber.capabilities import SCOPES, STATES, CapabilitySet
from lemonfiber.credential import Credential, Session
from lemonfiber.envelope import expect, parse_envelope
from lemonfiber.files import PICTURE_MOST, PICTURE_TYPES, BundleFile, Picture
from lemonfiber.jobs import Ended, Finished, JobStanding, Running
from lemonfiber.problems import (
    ClaimRefusedError,
    NoSuchJobError,
    PasswordRefusedError,
    UnreadableResponseError,
)
from lemonfiber.unrecognised import UnrecognisedWord

if TYPE_CHECKING:
    from lemonfiber._generated import CapabilityState, EndedEnvelope, Envelope, LogEnvelope, MintedKey
    from lemonfiber._generated.kinds.capabilities import StalledAct
    from lemonfiber._generated.refusals.listed import RefusalCode
    from lemonfiber._protocol.calls import Answer

REFUSED_AT_THE_DOOR: Final = "That is not the password, or none is configured."
"""What a refused password is told where the stack said nothing readable."""

CLAIM_REFUSED: Final = (
    "That key link collects no key: it may have collected its key already, or its claim may have lapsed. "
    "Ask for the key to be minted as a claim again."
)
"""What a refused claim is told where the stack said nothing readable."""


NO_SUCH_JOB: Final[RefusalCode] = "ASK-7"
"""The code the refusal of a job's name itself carries."""


FINISHED_KINDS: Final = frozenset(
    kind for route in ROUTES if route.path == "/api/jobs/{job}" for kind in route.kinds
) - {"job", "ended"}
"""Every kind the contract lists finished work as answering with."""


def succeeded(answer: Answer) -> bool:
    """Tell whether an answer is a success."""
    return HTTPStatus.OK <= answer.status < HTTPStatus.MULTIPLE_CHOICES


def envelope_of(answer: Answer) -> Envelope:
    """Read an answer as one envelope, or raise the refusal it is."""
    if not succeeded(answer):
        raise refusal_of(answer)
    return parse_envelope(answer.body)


def envelopes_of(answer: Answer) -> list[Envelope]:
    """Read an answer of one envelope a line, or raise the refusal it is."""
    if not succeeded(answer):
        raise refusal_of(answer)
    return [parse_envelope(line) for line in answer.body.splitlines() if line.strip()]


def log_lines_of(answer: Answer) -> list[LogEnvelope]:
    """Read an answer of one `log` envelope a line, refusing a line of another kind, or raise the refusal it is."""
    return [expect(envelope, "log") for envelope in envelopes_of(answer)]


def bundle_of(name: str, answer: Answer) -> BundleFile:
    """Keep a handed-over file as it arrived, or raise the refusal it is."""
    if not succeeded(answer):
        raise refusal_of(answer)
    return BundleFile(name, answer.body, answer.headers.get("content-type"))


def picture_of(answer: Answer) -> Picture:
    """Keep a picture as it arrived, refusing anything but a raster image of at most `PICTURE_MOST` bytes."""
    if not succeeded(answer):
        raise refusal_of(answer)
    if declared_over(answer.headers, PICTURE_MOST) or len(answer.body) > PICTURE_MOST:
        msg = f"the picture is larger than the {PICTURE_MOST} bytes a picture is at most, and none of it was kept"
        raise UnreadableResponseError(msg)
    labelled = answer.headers.get("content-type", "")
    media_type = labelled.partition(";")[0].strip().lower()
    if media_type not in PICTURE_TYPES:
        shown = repr(labelled) if labelled else "no type"
        msg = f"the picture is labelled {shown}, and a picture is one of {', '.join(PICTURE_TYPES)}"
        raise UnreadableResponseError(msg)
    return Picture(answer.body, media_type)


def standing_of(job: str, answer: Answer) -> JobStanding:
    """Read where work stands from the status and the kind together.

    A `404` that is the refusal of the name itself, by its code or said in prose, is no such job:
    a name nobody minted, one forgotten, and one another credential started alike. An answer
    that is none of the three places work can stand is refused.
    """
    if answer.status == HTTPStatus.NOT_FOUND and (
        problem_in(answer.body) is None or code_in(answer.body) == NO_SUCH_JOB
    ):
        raise NoSuchJobError(job)
    envelope = envelope_of(answer)
    kind = envelope["kind"]
    if (answer.status, kind) == (HTTPStatus.ACCEPTED, "job"):
        return Running(job, expect(envelope, "job"))
    if (answer.status, kind) == (HTTPStatus.OK, "ended"):
        return Ended(job, with_why(expect(envelope, "ended")))
    if answer.status == HTTPStatus.OK and kind in FINISHED_KINDS:
        return Finished(job, envelope)
    msg = f"it is a {kind!r} document at status {answer.status}, which says nothing of where work stands"
    raise UnreadableResponseError(msg)


def with_why(ended: EndedEnvelope) -> EndedEnvelope:
    """Return the answer of work that ended, refusing one that does not say why in a word."""
    data = cast("object", ended["data"])
    why = cast("dict[str, object]", data).get("ended") if isinstance(data, dict) else None
    if not isinstance(why, str):
        msg = "it says the work ended and not why, in a word"
        raise UnreadableResponseError(msg)
    return ended


def capabilities_of(answer: Answer) -> CapabilitySet:
    """Read the stack's capabilities as they stood when the answer arrived, or raise the refusal it is.

    A capability name this client does not know is kept, and a state or a scope it
    was not generated with is kept as `UnrecognisedWord`, never refused; a state or a
    scope that is not text, or a stack named by anything but text, is not a
    document lemonfiber writes.
    """
    arrived = dt.datetime.now(dt.UTC)
    data = cast("object", expect(envelope_of(answer), "capabilities")["data"])
    answered = cast("dict[str, object]", data) if isinstance(data, dict) else {}
    held = answered.get("capabilities")
    if not isinstance(held, dict):
        msg = f"the capabilities are {held!r}, and they are an object keyed by path"
        raise UnreadableResponseError(msg)
    scope = answered.get("scope")
    if not isinstance(scope, str):
        msg = f"the scope is {scope!r}, and a scope is a word"
        raise UnreadableResponseError(msg)
    stack = answered.get("stack")
    if stack is not None and not isinstance(stack, str):
        msg = f"the stack is {stack!r}, and it is named by text or not at all"
        raise UnreadableResponseError(msg)
    stalled = answered.get("stalled")
    if stalled is None:
        stalled = []
    if not isinstance(stalled, list) or not all(
        isinstance(act, dict) for act in cast("list[object]", stalled)
    ):
        msg = f"the stalled acts are {stalled!r}, and they are a list of objects"
        raise UnreadableResponseError(msg)
    states: dict[str, CapabilityState | UnrecognisedWord] = {}
    for path, state in cast("dict[object, object]", held).items():
        if not isinstance(path, str) or not isinstance(state, str):
            msg = f"{path!r} is {state!r}, and a capability's state is a word"
            raise UnreadableResponseError(msg)
        states[path] = UnrecognisedWord.among(STATES, state)
    return CapabilitySet(
        types.MappingProxyType(states),
        arrived,
        UnrecognisedWord.among(SCOPES, scope),
        stack,
        tuple(cast("list[StalledAct]", stalled)),
    )


def session_of(answer: Answer) -> Session:
    """Read the door's answer as a session, or raise why there is none."""
    if answer.status == HTTPStatus.UNAUTHORIZED:
        raise PasswordRefusedError(
            sentence_in(answer.body) or REFUSED_AT_THE_DOOR,
            status=answer.status,
            code=code_in(answer.body),
            problem=problem_in(answer.body),
        )
    data = expect(envelope_of(answer), "admission")["data"]
    return Session(Credential(data["token"]), instant(data["until"]), data.get("member"), data.get("name"))


def collected_of(answer: Answer) -> MintedKey:
    """Read the collection door's answer as the key it collected, or raise why it collected none.

    The door takes no credential, so a request it turns away at 401 was turned
    away for its claim.
    """
    if answer.status == HTTPStatus.UNAUTHORIZED:
        raise ClaimRefusedError(
            sentence_in(answer.body) or CLAIM_REFUSED,
            status=answer.status,
            code=code_in(answer.body),
            problem=problem_in(answer.body),
        )
    return expect(envelope_of(answer), "minted-key")["data"]


def instant(written: object) -> dt.datetime:
    """Read an instant as this product writes one, whole seconds since the Unix epoch, in UTC."""
    msg = f"{written!r} is not an instant"
    if isinstance(written, bool) or not isinstance(written, int) or written < 0:
        raise UnreadableResponseError(msg)
    try:
        return dt.datetime.fromtimestamp(written, dt.UTC)
    except (OverflowError, OSError, ValueError) as unreadable:
        raise UnreadableResponseError(msg) from unreadable
