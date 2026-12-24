# Copyright (c) 2026 NightWorksIO
"""A word of a closed set this client was not generated with: held as it arrived, and never a listed word."""

import pytest

from lemonfiber import UnrecognisedWord
from lemonfiber.capabilities import SCOPES, STATES, is_scope, is_state

LISTED = ("released", "let-go", "quiet")


@pytest.mark.parametrize("word", LISTED)
def test_a_listed_word_is_answered_as_the_listed_word_itself(word: str) -> None:
    among = UnrecognisedWord.among(LISTED, word)
    assert among == word
    assert type(among) is str


@pytest.mark.parametrize("word", ["paused", "Released", "released ", "", "quiet\n", "ausgelaufen ✓"])
def test_a_word_the_list_lacks_is_held_exactly_as_it_arrived(word: str) -> None:
    among = UnrecognisedWord.among(LISTED, word)
    assert among == UnrecognisedWord(word)
    assert isinstance(among, UnrecognisedWord)
    assert among.word == word
    assert str(among) == word


def unlooked(held: UnrecognisedWord) -> object:
    """Return a value as a caller holds it before it looks: of no type it knows yet."""
    return held


def test_it_is_never_a_word_the_list_holds_holding_one_of_its_words_included() -> None:
    held = unlooked(UnrecognisedWord("released"))
    assert held != "released"
    assert held not in LISTED
    assert not isinstance(held, str)
    match held:
        case "released" | "let-go" | "quiet":
            reached = "listed"
        case UnrecognisedWord(word):
            reached = f"a word this client has none for: {word}"
        case _:
            reached = "neither"
    assert reached == "a word this client has none for: released"


@pytest.mark.parametrize("word", sorted(STATES))
def test_no_narrower_accepts_one_holding_a_listed_state(word: str) -> None:
    assert is_state(word)
    assert not is_state(UnrecognisedWord(word))


@pytest.mark.parametrize("word", sorted(SCOPES))
def test_no_narrower_accepts_one_holding_a_listed_scope(word: str) -> None:
    assert is_scope(word)
    assert not is_scope(UnrecognisedWord(word))


def test_it_is_a_value_held_by_its_word() -> None:
    assert UnrecognisedWord.among(LISTED, "x") == UnrecognisedWord("x")
    assert UnrecognisedWord("x") != UnrecognisedWord("y")
    assert len({UnrecognisedWord("x"), UnrecognisedWord("x")}) == 1
    assert repr(UnrecognisedWord("x")) == "UnrecognisedWord(word='x')"


@pytest.mark.parametrize("value", ["rationed", "Available", "", 1, None])
def test_a_value_that_is_not_a_listed_state_or_scope_is_neither(value: object) -> None:
    assert not is_state(value)
    assert not is_scope(value)
