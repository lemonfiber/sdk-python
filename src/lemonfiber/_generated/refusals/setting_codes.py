# Copyright (c) 2026 NightWorksIO
"""What the contract says of each refusal code of the `SETTING` family.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .listed import ListedRefusal, RefusalCode

SETTING: typing.Final[typing.Mapping[RefusalCode, ListedRefusal]] = {
    "SETTING-1": ListedRefusal(
        "NO_SUCH_SETTING", 404, "Raised where nothing in this stack reads a setting by the name given."
    ),
    "SETTING-11": ListedRefusal(
        "NO_SUCH_SECRET",
        404,
        "Raised where no installed service's environment names a secret by the name given.",
    ),
    "SETTING-12": ListedRefusal(
        "NOT_ENTERED",
        400,
        "Raised where the secret named is not one the operator enters: lemonfiber mints it, a recipe keeps it, or it is a credential granted from another service.",
    ),
    "SETTING-13": ListedRefusal("SECRET_HELD", 409, "Raised where the secret named already holds a value."),
    "SETTING-14": ListedRefusal("NOT_WAITED_FOR", 409, "Raised where no service waits for the secret named."),
    "SETTING-15": ListedRefusal(
        "UNWRITABLE_SECRET",
        400,
        "Raised where a secret's value entered is empty or spans more than one line.",
    ),
    "SETTING-2": ListedRefusal(
        "A_SECRET", 400, "Raised where the name given is a secret's, which this command never writes."
    ),
    "SETTING-3": ListedRefusal(
        "TAKEN_ELSEWHERE",
        400,
        "Raised where the name given belongs to the other of the two commands that write settings.",
    ),
    "SETTING-4": ListedRefusal(
        "UNWRITABLE_VALUE", 400, "Raised where a value cannot be written as the setting asked for."
    ),
    "SETTING-5": ListedRefusal(
        "SETTINGS_MOVED",
        400,
        "Raised when a change answers an offer read against settings that have since moved.",
    ),
    "SETTING-6": ListedRefusal(
        "ALREADY_HOLDS", 400, "Raised where the setting already holds what the change asks for."
    ),
    "SETTING-7": ListedRefusal(
        "OUTSIDE_ITS_CHOICES",
        400,
        "Raised where a change would leave a setting holding a value outside its choices.",
    ),
    "SETTING-9": ListedRefusal(
        "OWNER_SET_UP",
        409,
        "Raised where `PLEX_LINK_MODE` would enter or leave `owner` for a request service already set up.",
    ),
}
"""What the contract says of each `SETTING` code."""
