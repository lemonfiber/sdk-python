# Copyright (c) 2026 NightWorksIO
"""A word of a closed set that this client was not generated with, as it arrived."""

from dataclasses import dataclass
from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from collections.abc import Iterable


@dataclass(frozen=True, slots=True)
class UnrecognisedWord:
    """A word of a closed set that this client was not generated with, as it arrived.

    A closed set is a field whose contract lists the words it may hold: a state,
    a scope, an outcome. A stack newer than this client may answer, in the
    interface version this client speaks, with a word the list it was generated
    with lacks. That word arrives as this rather than as a `str`, so it is never
    equal to a word the list holds, a narrower such as `is_state` never accepts
    it, and a `match` over the listed words reaches its `case _`. `word` is the
    word exactly as the answer gave it, and `str()` gives it back unchanged.
    """

    word: str
    """The word, exactly as the answer gave it."""

    @override
    def __str__(self) -> str:
        """Return the word, exactly as the answer gave it."""
        return self.word

    @staticmethod
    def among[T: str](listed: Iterable[T], word: str) -> T | UnrecognisedWord:
        """Return `word` as the listed word it is, or as `UnrecognisedWord` where `listed` lacks it."""
        for known in listed:
            if known == word:
                return known
        return UnrecognisedWord(word)
