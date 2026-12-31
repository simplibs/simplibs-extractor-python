from typing import Final
# Outers
from ..actions import (
    RemovePythonComments,
    RemovePythonDecorators,
    RemovePythonDocstrings,
    RemovePythonImports,
    TidyPythonWhitespace,
)


PYTHON_NO_IMPORTS: Final = (
    RemovePythonComments()
    >> RemovePythonDocstrings()
    >> RemovePythonImports()
    >> RemovePythonDecorators()
    >> TidyPythonWhitespace(keep_blank_lines=False)
)
"""Python reduced to its logic: no comments, docstrings, imports or decorators, and no blank lines."""


_DESIGN_NOTES = """
# PYTHON_NO_IMPORTS — The Logic and Nothing Else

## Purpose
The steps of `python/code-no-imports`.

## Compact, Not Tidy
`TidyPythonWhitespace(keep_blank_lines=False)` removes every blank line of the
code, never one inside a string. This is
the shortest form, meant for a reader (or a model) that needs the code and
not its layout.
"""
