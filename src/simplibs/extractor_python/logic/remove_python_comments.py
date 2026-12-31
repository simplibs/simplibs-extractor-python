from simplibs.extractor.exceptions import SimplibsExtractorError
from simplibs.text import remove_spans
from simplibs.validate import validate_call
# Outers
from ..annotations import OnError
# Inners
from ._helpers import collect_comment_spans, guarded_parse, strip_bom


@validate_call(exception=SimplibsExtractorError)
def remove_python_comments(text: str, *, on_error: OnError = "raise") -> str:
    """Remove all comments from a Python source.

    Args:
        text: The Python source.
        on_error: `"raise"` for a card when the text cannot be tokenized, `"keep"` to return it unchanged.

    Returns:
        The text without comments. A line that held only a comment disappears.

    Raises:
        ParamError: The text cannot be tokenized and `on_error` is `"raise"`.
    """

    # 1. Find the comments; None means the text could not be read and `on_error` is "keep"
    source = strip_bom(text)
    spans = guarded_parse(source, on_error, collect_comment_spans)
    if spans is None:
        return text

    # 2. Cut them; strings that merely contain a `#` were never found
    return remove_spans(source, spans)


_DESIGN_NOTES = """
# remove_python_comments — The Comments Out, The Code Untouched

## Purpose
A step of the profiles `python/code-clean` and `python/code-no-imports`.

## Guarantee
For a text that parses, the syntax tree of the result is the same as the tree
of the original: nothing but comments (and the blanks and empty lines they
left) is removed.

## Idempotent
A second run finds nothing and returns the very same text.
"""
