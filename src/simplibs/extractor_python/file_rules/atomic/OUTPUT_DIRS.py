from typing import Final
from simplibs.rules import Rule
# Outers
from ...constants import PYTHON_OUTPUT_DIR_NAMES
# Inners
from .root_dir_in import root_dir_in


OUTPUT_DIRS: Final[Rule] = root_dir_in(PYTHON_OUTPUT_DIR_NAMES)
"""The file lies inside a build-output folder at the root of the source."""


_DESIGN_NOTES = """
# OUTPUT_DIRS — Generated Files

## Purpose
Part of the strict Python exclusion. See `PYTHON_OUTPUT_DIR_NAMES`.
Only the first folder is judged (`root_dir_in`): `src/pkg/build/` is a package.
"""
