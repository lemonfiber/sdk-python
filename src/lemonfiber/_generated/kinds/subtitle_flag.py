# Copyright (c) 2026 NightWorksIO
"""The `subtitle-flag` envelope, and the shapes only `subtitle-flag` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class SubtitleFlagEnvelope(typing.TypedDict):
    """The envelope carrying `subtitle-flag`."""

    api_version: int
    data: SubtitleFlagReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["subtitle-flag"]


class SubtitleFlagReport(typing.TypedDict):
    """What a member's flag of a subtitle came to, in the household's words alone."""

    flagged: SubtitleFlagging
    """What came of the flag."""
    id: str
    """The title or episode, by the identifier the shelf lists it under."""
    language: str
    """The subtitle's language as the flag named it: an ISO 639-1 code, or the name of one
    of the household's subtitle languages.
    """
    rehearsed: bool
    """Whether this was a rehearsal: what would have happened, with none of it done."""


type SubtitleFlagging = typing.Literal["looking", "none-placed"]
"""What came of a member's flag of a subtitle."""


__all__ = [
    "SubtitleFlagEnvelope",
    "SubtitleFlagReport",
    "SubtitleFlagging",
]
