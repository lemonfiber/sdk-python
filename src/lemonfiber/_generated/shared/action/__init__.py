# Copyright (c) 2026 NightWorksIO
"""The shapes `plugins` and `undo` both carry, gathered from its parts.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

from . import action_delete as _action_delete
from . import undo_left as _undo_left

from .action_delete import *
from .undo_left import *

__all__: list[str] = []
__all__ += _action_delete.__all__
__all__ += _undo_left.__all__
