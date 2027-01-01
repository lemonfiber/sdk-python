# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `LIFE` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

LIFE: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "LIFE-10": ListedRefusal(
        "RESTART_MOVED",
        400,
        "Raised where a restart names an offer that is not the one a fresh look at the stack builds.",
    ),
    "LIFE-11": ListedRefusal(
        "MOUNT_LINKED", 409, "Raised when a start finds a service's mount source reached through a link."
    ),
    "LIFE-12": ListedRefusal(
        "OFFLINE_INSTALL_MOVED",
        400,
        "Raised where an `up` or a `switch` names an offer that is not the install a fresh look at the stack offers.",
    ),
    "LIFE-13": ListedRefusal(
        "OFFLINE_INSTALL_UNANSWERED",
        409,
        "Raised where a start would install a part this build carries and nobody said yes.",
    ),
    "LIFE-14": ListedRefusal(
        "OFFLINE_INSTALL_UNHELD", 409, "Raised where an install a start was agreed to did not hold."
    ),
    "LIFE-15": ListedRefusal(
        "OFFLINE_INSTALL_UNREAD",
        409,
        "Raised where a start would install a part whose install could not be read.",
    ),
    "LIFE-16": ListedRefusal(
        "PULL_THROTTLED",
        503,
        "Raised when a registry went on refusing an image for its rate limit after every run again of the start, fetch or run that pulls it.",
    ),
    "LIFE-17": ListedRefusal(
        "MOUNT_UNOWNED",
        409,
        "Raised when a start finds a directory of the stack's own on the way to a service's mount source that is another user's.",
    ),
    "LIFE-18": ListedRefusal(
        "UNCLAIMED_STOPPED",
        409,
        "Raised when the first start of a service the stack held back could not claim the part in front of it, and stopped it again.",
    ),
    "LIFE-19": ListedRefusal(
        "UNCLAIMED_RUNNING",
        500,
        "Raised when a part lemonfiber could not claim is still running because stopping it again failed too.",
    ),
    "LIFE-20": ListedRefusal(
        "RESTART_UNMET",
        409,
        "Raised when a restart reaches a service waiting for one whose container was never created.",
    ),
    "LIFE-22": ListedRefusal(
        "RUN_STILL_GOING",
        409,
        "Raised when a service that runs on a schedule was still running once an operation that stops the stack for its files had waited for it.",
    ),
    "LIFE-23": ListedRefusal(
        "CLIENT_SILENT",
        409,
        "Raised when an act told to wait for the downloads ended its wait on a client that did not say what it is downloading.",
    ),
    "LIFE-3": ListedRefusal("ALREADY_WORKING", 409, "Another run is already working on this stack."),
    "LIFE-4": ListedRefusal(
        "REGISTRY_REFUSED", 400, "Fetching images is switched off, so there was nothing to fetch with."
    ),
}
"""What the contract says of each `LIFE` code."""
