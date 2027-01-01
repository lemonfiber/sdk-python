# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `ADMIT` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

ADMIT: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "ADMIT-10": ListedRefusal(
        "NOT_A_PASSWORD", 400, "Raised when what was offered at the door is not a password."
    ),
    "ADMIT-11": ListedRefusal(
        "KEY_IN_THE_CLEAR",
        403,
        "Raised when a key arrived from another machine over a connection its pin does not verify.",
    ),
    "ADMIT-12": ListedRefusal(
        "NOT_FOR_A_KEY", 403, "Raised when a key asked for something its scope does not reach."
    ),
    "ADMIT-13": ListedRefusal("NOT_OPEN", 401, "Raised when a claim names an invitation that is not open."),
    "ADMIT-14": ListedRefusal(
        "SHORT_CHOICE",
        400,
        "Raised when the password chosen at a claim is shorter than the least this takes.",
    ),
    "ADMIT-15": ListedRefusal(
        "CODE_NOT_WAITING",
        401,
        "Raised when a sign-in by a code names a handle that waits on nothing for this caller.",
    ),
    "ADMIT-16": ListedRefusal(
        "TOO_MANY_CODES", 429, "Raised when one source has asked for as many codes to sign in by as it may."
    ),
    "ADMIT-17": ListedRefusal(
        "SIGNS_IN_BY_PASSWORD",
        409,
        "Raised when a code to sign in by is asked of a household whose members sign in with a password.",
    ),
    "ADMIT-18": ListedRefusal(
        "NOT_A_CODE_REQUEST",
        400,
        "Raised when what was sent to ask for or finish a sign-in by a code cannot be read.",
    ),
    "ADMIT-19": ListedRefusal(
        "NO_SESSION",
        500,
        "Raised when this machine would not supply the bytes a session's secret is made of.",
    ),
    "ADMIT-20": ListedRefusal(
        "WAKE_UNASKED",
        403,
        "Raised when a wake is confirmed by the wake cookie without the surface's own header.",
    ),
    "ADMIT-21": ListedRefusal(
        "CLAIMED_ALREADY",
        401,
        "Raised when a claim carries the secret of an invitation somebody used before.",
    ),
    "ADMIT-22": ListedRefusal("CHOOSE_FIRST", 403, "Raised when somebody signs in with a one-time code."),
    "ADMIT-23": ListedRefusal(
        "CLAIM_UNANSWERED",
        503,
        "Raised when the service that sets an invited person's password did not answer.",
    ),
    "ADMIT-24": ListedRefusal(
        "RESET_UNFINISHED", 403, "Raised when somebody signs in to an account whose reset was not finished."
    ),
    "ADMIT-4": ListedRefusal(
        "NOT_ADMITTED", 403, "Raised when a request carried no token, session or key this run admits."
    ),
    "ADMIT-5": ListedRefusal(
        "ELSEWHERE", 403, "Raised when a request said it came from somewhere this server is not."
    ),
    "ADMIT-6": ListedRefusal(
        "NOT_YOURS", 403, "Raised when an account asked for something that is not its to ask for."
    ),
    "ADMIT-7": ListedRefusal(
        "UNCONFIRMED", 403, "Raised when the media server could not say whether an account is still one."
    ),
    "ADMIT-8": ListedRefusal(
        "NOT_THE_PASSWORD", 401, "Raised when the password offered at the door was wrong, or none is set."
    ),
    "ADMIT-9": ListedRefusal(
        "TOO_MANY_ATTEMPTS", 429, "Raised when the door has been given too many wrong passwords lately."
    ),
}
"""What the contract says of each `ADMIT` code."""
