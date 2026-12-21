# Copyright (c) 2026 NightWorksIO
"""An answer's objects, each printed without the values the contract marks secret."""

from typing import TYPE_CHECKING, Final, cast, override

from lemonfiber._generated import HIDDEN

if TYPE_CHECKING:
    from collections.abc import Iterable, Mapping

    from lemonfiber._generated import Envelope

UNSHOWN: Final = "(hidden)"
"""What stands where a secret's value was."""


class Hiding(dict[str, object]):
    """A JSON object holding a secret: the dict it is in every way, but for a representation leaving the value out."""

    def __init__(
        self,
        held: Mapping[str, object] | Iterable[tuple[str, object]] = (),
        hidden: frozenset[str] | None = None,
    ) -> None:
        """Hold what a dict would, hiding the properties named, or every one any kind marks where none is named."""
        super().__init__(held)
        self._hidden = frozenset[str]().union(*HIDDEN.values()) if hidden is None else hidden

    @override
    def __repr__(self) -> str:
        return repr({**self, **dict.fromkeys(self.keys() & self._hidden, UNSHOWN)})

    @override
    def copy(self) -> Hiding:
        """Return a shallow copy hiding the same properties."""
        return Hiding(self, self._hidden)


def hiding(envelope: Envelope) -> Envelope:
    """Return an envelope printed without the values its kind marks secret, or itself where it marks none.

    Every object and list in its data is rebuilt rather than changed where it
    stands, and none by recursion, so data of any depth is read.
    """
    hidden = HIDDEN.get(envelope["kind"])
    if hidden is None:
        return envelope
    top: dict[str, object] = {**envelope}
    waiting: list[dict[str, object] | list[object]] = []
    top["data"] = rebuilt(top["data"], hidden, waiting)
    for holder in waiting:
        if isinstance(holder, dict):
            for key, value in holder.items():
                holder[key] = rebuilt(value, hidden, waiting)
        else:
            for at, value in enumerate(holder):
                holder[at] = rebuilt(value, hidden, waiting)
    return cast("Envelope", top)


def rebuilt(value: object, hidden: frozenset[str], waiting: list[dict[str, object] | list[object]]) -> object:
    """Return a shallow copy of an object or a list, noted in `waiting` for what it holds, or any other value itself."""
    copied: dict[str, object] | list[object]
    if isinstance(value, dict):
        fields = cast("dict[str, object]", value)
        copied = Hiding(fields, hidden) if fields.keys() & hidden else dict(fields)
    elif isinstance(value, list):
        copied = list(cast("list[object]", value))
    else:
        return value
    waiting.append(copied)
    return copied
