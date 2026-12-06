# Copyright (c) 2026 NightWorksIO
"""The `subtitle-languages` envelope, and the shapes only `subtitle-languages` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing


class SubtitleLanguagesEnvelope(typing.TypedDict):
    """The envelope carrying `subtitle-languages`."""

    api_version: int
    data: SubtitleLanguagesReport
    host: typing.NotRequired[str | None]
    job: typing.NotRequired[str | None]
    kind: typing.Literal["subtitle-languages"]


class SubtitleLanguagesReport(typing.TypedDict):
    """The household's subtitle languages as a member is offered them: each by its name alone,
    most wanted first.
    """

    languages: list[str]
    """Each language's name in English, most wanted first; empty where none is wanted."""


__all__ = [
    "SubtitleLanguagesEnvelope",
    "SubtitleLanguagesReport",
]
