from collections.abc import Collection
from pathlib import Path
from simplibs.rules import Rule, UserRule


def root_dir_in(names: Collection[str]) -> Rule:
    """A rule: the first folder of the path has one of the names.

    Args:
        names: The folder names.

    Returns:
        A rule on a path relative to the source folder.
    """

    # 1. The first part counts only when something lies under it
    def first_folder_is_listed(path: object) -> bool:
        parts = Path(path).parts
        return len(parts) > 1 and parts[0] in names

    return UserRule(first_folder_is_listed)


_DESIGN_NOTES = """
# root_dir_in — A Folder at the Root Only

## Purpose
`build`, `dist`, `out` and `env` are build output or an environment at the root
of a project, and ordinary package names below it (`pip/_internal/operations/build`).

## Relative Paths
The rule reads the FIRST part, so it is meant for paths relative to the source
folder, which is what a profile judges. An absolute path starts with `/` or a
drive and never matches.
"""
