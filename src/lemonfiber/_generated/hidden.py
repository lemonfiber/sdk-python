# Copyright (c) 2026 NightWorksIO
"""The properties each kind marks secret, whose values are left out of what it is printed as.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import types
import typing

from .envelope import Kind

HIDDEN: typing.Final[typing.Mapping[Kind, frozenset[str]]] = types.MappingProxyType(
    {
        "administrator-reset": frozenset({"password"}),
        "admission": frozenset({"token"}),
        "grant": frozenset({"token"}),
        "invitation": frozenset({"code", "join", "link"}),
        "key-claim": frozenset({"link"}),
        "minted-key": frozenset({"secret"}),
        "play": frozenset({"stream_from"}),
        "sign-in-code": frozenset({"code", "waiting"}),
        "tuned": frozenset({"direct", "transcoded"}),
    }
)
"""Each kind carrying a secret, to the name of every property marked as one, wherever in the kind it sits."""


__all__ = [
    "HIDDEN",
]
