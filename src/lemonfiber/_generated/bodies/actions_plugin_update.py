# Copyright (c) 2026 NightWorksIO
"""The action posted to `/api/actions/plugin-update`, and the shapes only `/api/actions/plugin-update` carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import dataclasses

from ..actions import ActionRequest
from ..shared.signer import Signer


@dataclasses.dataclass(frozen=True, kw_only=True, slots=True)
class PluginUpdateAction(ActionRequest):
    """The action `plugin-update`, with the arguments it is posted with. `approved`, `declined` and `offer` carry the operator's yes."""

    ACTION = "plugin-update"

    offer: str | None = None
    """What was read before answering — the offer a repair's yes was read in, the
    listing a restore's was, what a replacement would stop — as it named itself.
    """
    plugin: str | None = None
    """The plugin an update or a removal acts on, by the id the record of what is
    installed lists it under.
    """
    source: str | None = None
    """Where a plugin comes from: its name in the catalogue, its directory on this
    machine or the `plugin.toml` inside it, or a git repository, at a branch, tag or
    commit named after its last `@`. An update given none takes the plugin's own id in
    the catalogue.
    """
    signers: list[Signer] = dataclasses.field(default_factory=lambda: [])
    """Who the operator names as signing a plugin's images: each a P-256 public key as
    `{\"pem\": …}`, or a keyless identity as `{\"issuer\": …, \"subject\": …, \"repository\": …}`.
    Checked for a source the operator names, and never applied to a plugin named from the
    catalogue or the bundle.
    """
    approved: list[str] = dataclasses.field(default_factory=lambda: [])
    """Every value a recipe would carry elsewhere that is approved, as `value@destination`,
    every privileged shape, as `shape@service`, and every credential granted to a
    plugin, as `setting@plugin`, exactly as the reading lists them.
    """
    declined: list[str] = dataclasses.field(default_factory=lambda: [])
    """Every credential of another service a plugin's reading names that the operator
    declines, as `setting@plugin`, exactly as the reading lists it: it does not cross,
    and the install or update goes on without it.
    """
    inputs: list[str] = dataclasses.field(default_factory=lambda: [], repr=False)
    """Every value the operator supplies for an input a recipe asks for, as `name=value`.
    What follows the `=` may be a secret, and is never repeated back.
    """
    dry_run: bool = False
    """Whether to rehearse: write nothing, and answer with what the action would do."""


__all__ = [
    "PluginUpdateAction",
]
