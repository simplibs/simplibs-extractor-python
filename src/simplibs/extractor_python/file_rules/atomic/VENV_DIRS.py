from typing import Final
from simplibs.path.rules import AnyParentNameIs
from simplibs.rules import IsIn, Rule
# Outers
from ...constants import PYTHON_VENV_DIR_NAMES
# Inners
from .root_dir_in import root_dir_in


VENV_DIRS: Final[Rule] = (
    AnyParentNameIs(IsIn(tuple(name for name in PYTHON_VENV_DIR_NAMES if name != "env")))
    | root_dir_in(("env",))
)
"""The file lies inside a Python virtual environment folder."""


_DESIGN_NOTES = """
# VENV_DIRS — The Interpreter's Own Packages

## Purpose
Part of the strict Python exclusion. See `PYTHON_VENV_DIR_NAMES` for the names
and the known limit.
`env` is also a package name, so it counts only as the first folder.
"""
