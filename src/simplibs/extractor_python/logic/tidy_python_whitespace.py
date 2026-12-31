import re
from simplibs.extractor.exceptions import SimplibsExtractorError
from simplibs.text import remove_empty_lines, squeeze_blank_lines, strip_trailing_spaces, trim_blank_edges
from simplibs.validate import validate_call
# Outers
from ..annotations import OnError
# Inners
from ._helpers import find_string_spans, guarded_parse, strip_bom


# A NUL cannot be part of a Python source, so the mark cannot collide with one
_MARK = re.compile("\x00(\\d+)\x00")

# A `\` before an empty line ends the statement there; taking the line away would join the next one to it
_CONTINUED_INTO_BLANK = re.compile(r"\\\n[ \t]*(?=\n)")


@validate_call(exception=SimplibsExtractorError)
def tidy_python_whitespace(text: str, *, keep_blank_lines: bool = True, on_error: OnError = "raise") -> str:
    """Tidy the whitespace of a Python source without changing any string in it.

    Args:
        text: The Python source.
        keep_blank_lines: True leaves one blank line at most and none at the edges; False removes every blank line.
        on_error: `"raise"` for a card when the text cannot be tokenized, `"keep"` to return it unchanged.

    Returns:
        The text without trailing spaces, with its blank lines squeezed or removed.

    Raises:
        ParamError: The text cannot be tokenized and `on_error` is `"raise"`.
    """

    # 1. Where the strings are
    source = strip_bom(text)
    spans = guarded_parse(source, on_error, find_string_spans)
    if spans is None:
        return text

    # 2. Hide them behind marks, one line each
    hidden: list[str] = []
    pieces: list[str] = []

    def hide(value: str) -> str:
        hidden.append(value)
        return f"\x00{len(hidden) - 1}\x00"

    previous = 0
    for start, end in spans:
        pieces += [source[previous:start], hide(source[start:end])]
        previous = end
    pieces.append(source[previous:])
    masked = _CONTINUED_INTO_BLANK.sub(lambda match: hide(match.group()), "".join(pieces))

    # 3. Clean what is left
    masked = strip_trailing_spaces(masked)
    if keep_blank_lines:
        masked = trim_blank_edges(squeeze_blank_lines(masked, max_consecutive=1))
    else:
        masked = remove_empty_lines(masked)

    # 4. Put the hidden pieces back
    return _MARK.sub(lambda match: hidden[int(match.group(1))], masked)


_DESIGN_NOTES = """
# tidy_python_whitespace — Cleaning Around the Strings

## Purpose
The last step of the presets. The general cleanup of `simplibs-text` does not
know what a string is, so it took blank lines and trailing spaces out of SQL,
templates and help texts, and the values of the program changed.

## How
The strings are hidden behind marks, the functions of `simplibs-text` clean the
rest, and the strings come back as they were.

## The Two Shapes
`keep_blank_lines=True` gives what `CLEANUP_WHITESPACE` of `simplibs-text`
gives, `False` what `COMPACT` gives — outside the strings.
"""
