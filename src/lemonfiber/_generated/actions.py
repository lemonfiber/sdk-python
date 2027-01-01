# Copyright (c) 2026 NightWorksIO
"""Every action the web API takes, what the contract says of each, and what each request is.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses
import types
import typing

type ActionName = typing.Literal[
    "accept",
    "adopt",
    "announce-prove",
    "announce-reload",
    "announce-replay",
    "ask",
    "backup",
    "bandwidth",
    "cleanup-apply",
    "cleanup-plan",
    "cleanup-prove",
    "companion-certificate",
    "companion-pair",
    "config-set",
    "credentials-grant",
    "credentials-revoke",
    "cross-seed-prove",
    "cross-seed-search",
    "device-approve",
    "diagnose",
    "down",
    "downloads-pause",
    "downloads-resume",
    "forget",
    "grant",
    "hosting-install",
    "hosting-remove",
    "household-allow",
    "household-approve",
    "household-decline",
    "household-handoff",
    "internal-certificate-replace",
    "invite",
    "logs-export",
    "metrics-prove",
    "metrics-regenerate",
    "migrate-adopt",
    "migrate-beside",
    "migrate-import",
    "migrate-replace",
    "notify-choose",
    "play",
    "playback-stats-backfill",
    "playback-stats-prove",
    "plugin-install",
    "plugin-prove",
    "plugin-remove",
    "plugin-run",
    "plugin-update",
    "pull",
    "push-woken",
    "quality-reapply",
    "quality-set",
    "quality-sync",
    "quality-upgrade",
    "reissue",
    "remove",
    "repair",
    "reset",
    "restart",
    "restore",
    "run",
    "search",
    "seed",
    "settings-clear",
    "settings-secret",
    "settings-set",
    "space",
    "spoke",
    "stop-seeding",
    "subtitle-flag",
    "subtitles-fetch",
    "subtitles-prove",
    "support",
    "switch",
    "tune",
    "undo",
    "uninstall",
    "up",
    "update",
    "walkthrough",
    "watch",
    "watched",
    "watched-hide",
    "wiring-fill",
]
"""Every action the web API takes, by the name it is posted to under `/api/actions/`."""


class ActionDescribed(typing.NamedTuple):
    """What the contract says of one action."""

    arguments: tuple[str, ...]
    """The name of every argument it takes, in the order the contract lists them."""
    consent: tuple[str, ...]
    """The arguments carrying the operator's yes, without which it writes nothing."""
    rehearsal: bool
    """Whether it takes `dry_run`, so it can be rehearsed before the real call."""


ACTIONS: typing.Final[typing.Mapping[ActionName, ActionDescribed]] = types.MappingProxyType(
    {
        "accept": ActionDescribed(("check", "disruptive"), (), False),
        "adopt": ActionDescribed((), (), True),
        "announce-prove": ActionDescribed((), (), True),
        "announce-reload": ActionDescribed((), (), True),
        "announce-replay": ActionDescribed(("line", "tracker", "filter"), (), True),
        "ask": ActionDescribed(("name", "id", "kind", "seasons", "unit", "found"), (), True),
        "backup": ActionDescribed(("service",), (), True),
        "bandwidth": ActionDescribed(
            ("down", "up", "active", "line", "cap", "exceeded", "unrestricted_for"), (), True
        ),
        "cleanup-apply": ActionDescribed(("id",), (), True),
        "cleanup-plan": ActionDescribed((), (), True),
        "cleanup-prove": ActionDescribed((), (), True),
        "companion-certificate": ActionDescribed(("password", "offer"), ("offer",), True),
        "companion-pair": ActionDescribed((), (), False),
        "config-set": ActionDescribed(("wait", "key", "value", "confirm"), ("confirm",), True),
        "credentials-grant": ActionDescribed(("offer", "plugin", "credential"), ("offer",), True),
        "credentials-revoke": ActionDescribed(("offer", "plugin", "credential"), ("offer",), True),
        "cross-seed-prove": ActionDescribed((), (), True),
        "cross-seed-search": ActionDescribed((), (), True),
        "device-approve": ActionDescribed(("code",), (), True),
        "diagnose": ActionDescribed(("only", "disruptive"), (), False),
        "down": ActionDescribed(("forms", "services", "wait"), (), True),
        "downloads-pause": ActionDescribed(("offer",), ("offer",), True),
        "downloads-resume": ActionDescribed(("offer",), ("offer",), True),
        "forget": ActionDescribed(("confirm", "unseen"), ("confirm",), True),
        "grant": ActionDescribed(("name", "device"), (), True),
        "hosting-install": ActionDescribed(("forms", "kept"), (), True),
        "hosting-remove": ActionDescribed(("kept",), (), True),
        "household-allow": ActionDescribed(("name", "policy", "requests", "days"), (), True),
        "household-approve": ActionDescribed(("request",), (), True),
        "household-decline": ActionDescribed(("request", "reason"), (), True),
        "household-handoff": ActionDescribed(("name",), (), True),
        "internal-certificate-replace": ActionDescribed(("offer",), ("offer",), True),
        "invite": ActionDescribed(
            ("name", "libraries", "age_limit", "unrated", "with_code", "confirm"), ("confirm",), True
        ),
        "logs-export": ActionDescribed(("forms", "services", "tail", "severity", "text"), (), True),
        "metrics-prove": ActionDescribed((), (), True),
        "metrics-regenerate": ActionDescribed((), (), True),
        "migrate-adopt": ActionDescribed(("confirm",), ("confirm",), True),
        "migrate-beside": ActionDescribed(("confirm",), ("confirm",), True),
        "migrate-import": ActionDescribed(("confirm",), ("confirm",), True),
        "migrate-replace": ActionDescribed(("offer",), ("offer",), True),
        "notify-choose": ActionDescribed(("backends",), (), True),
        "play": ActionDescribed(("device", "id", "pass"), (), True),
        "playback-stats-backfill": ActionDescribed((), (), True),
        "playback-stats-prove": ActionDescribed((), (), True),
        "plugin-install": ActionDescribed(
            ("offer", "source", "signers", "approved", "declined", "inputs"),
            ("offer", "approved", "declined"),
            True,
        ),
        "plugin-prove": ActionDescribed(("offer", "plugin"), ("offer",), True),
        "plugin-remove": ActionDescribed(("offer", "plugin"), ("offer",), True),
        "plugin-run": ActionDescribed(
            ("offer", "plugin", "recipe", "approved", "inputs"), ("offer", "approved"), True
        ),
        "plugin-update": ActionDescribed(
            ("offer", "plugin", "source", "signers", "approved", "declined", "inputs"),
            ("offer", "approved", "declined"),
            True,
        ),
        "pull": ActionDescribed(("forms",), (), True),
        "push-woken": ActionDescribed(("name", "id"), (), True),
        "quality-reapply": ActionDescribed((), (), True),
        "quality-set": ActionDescribed(("preset", "media_type", "confirm"), ("confirm",), True),
        "quality-sync": ActionDescribed((), (), True),
        "quality-upgrade": ActionDescribed(("confirm",), ("confirm",), True),
        "reissue": ActionDescribed(("name", "with_code", "lost", "confirm"), ("confirm",), True),
        "remove": ActionDescribed(("name", "offer"), ("offer",), True),
        "repair": ActionDescribed(
            ("disruptive", "offer", "agreed", "confirm"), ("offer", "agreed", "confirm"), True
        ),
        "reset": ActionDescribed(("offer",), ("offer",), True),
        "restart": ActionDescribed(("forms", "services", "offer"), ("offer",), True),
        "restore": ActionDescribed(("archive", "repoint", "offer", "confirm"), ("offer", "confirm"), True),
        "run": ActionDescribed(("service", "now"), (), True),
        "search": ActionDescribed(("disruptive", "term", "season"), (), False),
        "seed": ActionDescribed((), (), True),
        "settings-clear": ActionDescribed(("settings", "offer"), ("offer",), True),
        "settings-secret": ActionDescribed(("secret", "value"), (), True),
        "settings-set": ActionDescribed(("values", "offer"), ("offer",), True),
        "space": ActionDescribed(("only", "offer"), ("offer",), True),
        "spoke": ActionDescribed((), (), True),
        "stop-seeding": ActionDescribed(("offer", "download"), ("offer",), True),
        "subtitle-flag": ActionDescribed(("language", "name", "id"), (), True),
        "subtitles-fetch": ActionDescribed(("media_type", "item_id"), (), True),
        "subtitles-prove": ActionDescribed((), (), True),
        "support": ActionDescribed(("write", "logs", "filenames", "reveal", "confirm"), ("confirm",), True),
        "switch": ActionDescribed(("forms", "offer", "approved"), ("offer", "approved"), True),
        "tune": ActionDescribed(("device", "id", "stream", "stop"), (), True),
        "undo": ActionDescribed(("at", "offer"), ("offer",), True),
        "uninstall": ActionDescribed(("wait", "offer", "confirm", "tier"), ("offer", "confirm"), True),
        "up": ActionDescribed(("forms", "services", "offer", "approved"), ("offer", "approved"), True),
        "update": ActionDescribed(
            ("wait", "interrupt", "service", "offer", "confirm", "approved"),
            ("offer", "confirm", "approved"),
            True,
        ),
        "walkthrough": ActionDescribed(("item",), (), False),
        "watch": ActionDescribed(("forms",), (), True),
        "watched": ActionDescribed(("name", "id", "position", "ended"), (), True),
        "watched-hide": ActionDescribed(("hidden",), (), True),
        "wiring-fill": ActionDescribed(("service", "offer", "reason", "capability"), ("offer",), True),
    }
)
"""What the contract says of every action the web API takes, by name."""


def is_action_name(value: str) -> typing.TypeIs[ActionName]:
    """Tell whether a name is one of an action the web API takes."""
    return value in ACTIONS


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class ActionRequest:
    """One action the web API takes, with the arguments it is posted with."""

    ACTION: typing.ClassVar[ActionName]
    """The name it is posted to under `/api/actions/`."""

    def arguments(self) -> dict[str, object]:
        """Return the arguments it is posted with, each under the name the contract gives it.

        An argument Python reserves the name of is a field spelled with a trailing underscore,
        as `pass_` is posted as `pass`.
        """
        return {one.name.removesuffix("_"): getattr(self, one.name) for one in dataclasses.fields(self)}


__all__ = [
    "ACTIONS",
    "ActionDescribed",
    "ActionName",
    "ActionRequest",
    "is_action_name",
]
