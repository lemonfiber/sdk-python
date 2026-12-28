# Copyright (c) 2026 NightWorksIO
"""Where work stands, as each client reads it from the name the work was answered with."""

from typing import TYPE_CHECKING

import pytest

from lemonfiber import (
    BusyError,
    Ended,
    Finished,
    MissingError,
    NoSuchJobError,
    Running,
    StillRunningError,
    UnreadableResponseError,
    expect,
    read_envelope,
)
from tests.stack import Reply, envelope, example, problem

if TYPE_CHECKING:
    from tests.drivers import Driver
    from tests.stack import Stack

STARTED = envelope("job", {"job": "j-1", "action": "repair"})
ENDED = example("ended")


def test_work_still_going_is_running(client: Driver, stack: Stack) -> None:
    stack.reply("GET", "/api/jobs/j-1", Reply(202, STARTED))
    assert client.job("j-1") == Running("j-1", expect(read_envelope(STARTED), "job"))


def test_work_that_finished_answers_with_the_commands_document(client: Driver, stack: Stack) -> None:
    repaired = envelope("repair", {"done": True})
    stack.reply("GET", "/api/jobs/j-1", Reply(200, repaired))
    assert client.job("j-1") == Finished("j-1", read_envelope(repaired))


def test_work_that_ended_before_it_finished_is_ended(client: Driver, stack: Stack) -> None:
    stack.reply("DELETE", "/api/jobs/j-1", Reply(200, ENDED))
    released = client.release("j-1")
    assert isinstance(released, Ended)
    assert released == Ended("j-1", expect(read_envelope(ENDED), "ended"))
    assert released.envelope["data"]["ended"] == "released"
    assert stack.arrived[0].method == "DELETE"


NOWHERE = "it is a {!r} document at status {}, which says nothing of where work stands"
UNEXPLAINED = "it says the work ended and not why, in a word"


@pytest.mark.parametrize(
    ("status", "answered", "said"),
    [
        (200, STARTED, NOWHERE.format("job", 200)),
        (202, ENDED, NOWHERE.format("ended", 202)),
        (202, envelope("repair", {"done": True}), NOWHERE.format("repair", 202)),
        (200, envelope("status", {"services": []}), NOWHERE.format("status", 200)),
        (200, envelope("ended", {"job": "j-1", "action": "repair"}), UNEXPLAINED),
        (200, envelope("ended", {"job": "j-1", "action": "repair", "ended": 1}), UNEXPLAINED),
        (200, envelope("ended", "released"), UNEXPLAINED),
    ],
    ids=[
        "going, at the status of what is over",
        "ended, at the status of what still goes",
        "finished, at the status of what still goes",
        "a kind no work answers with",
        "ended for no reason",
        "ended for a reason that is no word",
        "ended with nothing told",
    ],
)
def test_an_answer_no_work_is_told_with_is_refused(
    client: Driver,
    stack: Stack,
    status: int,
    answered: dict[str, object],
    said: str,
) -> None:
    stack.reply("GET", "/api/jobs/j-1", Reply(status, answered))
    with pytest.raises(UnreadableResponseError) as refused:
        client.job("j-1")
    assert refused.value.what == said


def test_a_forgotten_name_answers_where_the_work_stood(client: Driver, stack: Stack) -> None:
    stack.reply("POST", "/api/jobs/j-1/forget", Reply(202, STARTED))
    assert client.forget("j-1") == Running("j-1", expect(read_envelope(STARTED), "job"))
    assert stack.arrived[0].method == "POST"


def test_a_name_refused_by_its_code_is_no_such_job(client: Driver, stack: Stack) -> None:
    refused = problem("ASK-7", "No work in this run goes by that name.")
    stack.reply("POST", "/api/jobs/j-9/forget", Reply(404, refused))
    with pytest.raises(NoSuchJobError):
        client.forget("j-9")


def test_a_name_this_run_never_issued_is_no_such_job(client: Driver, stack: Stack) -> None:
    stack.reply("GET", "/api/jobs/j-9", Reply(404, "No job by that name."))
    with pytest.raises(NoSuchJobError) as refused:
        client.job("j-9")
    assert refused.value.job == "j-9"
    assert str(refused.value) == "lemonfiber has no work by the name 'j-9' in this run."


def test_work_that_stopped_on_a_failure_is_its_refusal(client: Driver, stack: Stack) -> None:
    stack.reply("GET", "/api/jobs/j-1", Reply(404, problem("REPAIR-1", "The offer no longer stands.")))
    with pytest.raises(MissingError) as refused:
        client.job("j-1")
    assert refused.value.code == "REPAIR-1"


def test_work_held_up_by_other_work_is_busy(client: Driver, stack: Stack) -> None:
    stack.reply(
        "GET",
        "/api/jobs/j-1",
        Reply(409, problem("LIFECYCLE-1", "Another operation holds the stack.")),
    )
    with pytest.raises(BusyError):
        client.job("j-1")


def test_following_work_asks_until_it_is_no_longer_going(client: Driver, stack: Stack) -> None:
    repaired = envelope("repair", {"done": True})
    stack.reply("GET", "/api/jobs/j-1", Reply(202, STARTED), Reply(202, STARTED), Reply(200, repaired))
    assert client.follow(expect(read_envelope(STARTED), "job"), every=0.01) == Finished(
        "j-1",
        read_envelope(repaired),
    )
    assert len(stack.arrived) == 3


def test_following_work_gives_up_once_the_caller_says(client: Driver, stack: Stack) -> None:
    stack.reply("GET", "/api/jobs/j-1", Reply(202, STARTED))
    with pytest.raises(StillRunningError) as refused:
        client.follow("j-1", every=0.01, within=0.05)
    assert refused.value.job == "j-1"
    assert refused.value.waited >= 0.05
    assert str(refused.value) == f"The work 'j-1' was still going after {refused.value.waited:g} seconds."


def test_following_work_already_ended_asks_once(client: Driver, stack: Stack) -> None:
    stack.reply("GET", "/api/jobs/j-1", Reply(200, ENDED))
    assert client.follow("j-1", every=10.0, within=0.0) == Ended("j-1", expect(read_envelope(ENDED), "ended"))
