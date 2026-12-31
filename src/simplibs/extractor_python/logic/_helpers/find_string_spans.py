import io
import tokenize
from simplibs.text import Span
# Inners
from .SourceOffsets import SourceOffsets


# Python 3.12 splits an f-string (3.14 also a t-string) into several tokens; older versions know none of these
_OPENING = {getattr(tokenize, name) for name in ("FSTRING_START", "TSTRING_START") if hasattr(tokenize, name)}
_CLOSING = {getattr(tokenize, name) for name in ("FSTRING_END", "TSTRING_END") if hasattr(tokenize, name)}


def find_string_spans(text: str) -> list[Span]:
    """Find every string literal of a Python source.

    Args:
        text: A Python source without a byte order mark.

    Returns:
        A span for each literal, quotes and prefix included. An f-string is one span with everything inside it.
    """

    # 1. Plain strings are one token; an f-string runs from its start to the matching end
    offsets = SourceOffsets(text)
    spans: list[Span] = []
    depth = 0
    start = 0
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type in _OPENING:
            if depth == 0:
                start = offsets.token_offset(*token.start)
            depth += 1
        elif token.type in _CLOSING:
            depth -= 1
            if depth == 0:
                spans.append((start, offsets.token_offset(*token.end)))
        elif token.type == tokenize.STRING and depth == 0:
            spans.append((offsets.token_offset(*token.start), offsets.token_offset(*token.end)))

    return spans


_DESIGN_NOTES = """
# find_string_spans — What Whitespace Cleanup Must Not Touch

## Purpose
`tidy_python_whitespace` hides these spans before it cleans, so that blank
lines and trailing spaces inside a string keep their place.
"""
