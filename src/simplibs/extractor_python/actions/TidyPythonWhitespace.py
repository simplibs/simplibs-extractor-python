from simplibs.actions import create_action
from simplibs.extractor.exceptions import SimplibsExtractorError
# Outers
from ..logic import tidy_python_whitespace


TidyPythonWhitespace = create_action(
    tidy_python_whitespace,
    main_param="text",
    class_name="TidyPythonWhitespace",
    exception=SimplibsExtractorError,
    use_logging=False,
)
"""Action wrapping `tidy_python_whitespace` — whitespace cleanup that leaves strings alone."""


_DESIGN_NOTES = """
# TidyPythonWhitespace — Action Over `tidy_python_whitespace`

## Shape
Main input: `text`. Options: `keep_blank_lines` (default `True`), `on_error`. Text in, text out.
"""
