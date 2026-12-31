import io
import tokenize
from simplibs.text import Span
# Inners
from .SourceOffsets import SourceOffsets


def collect_comment_spans(text: str) -> list[Span]:
    """Run the tokenizer and turn every comment token into a span.

    Args:
        text: A Python source without a byte order mark.

    Returns:
        A span for each comment, from the blanks in front of it to the end of the comment.
    """

    # 1. Every COMMENT token, with the blanks in front of it
    offsets = SourceOffsets(text)
    spans: list[Span] = []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type != tokenize.COMMENT:
            continue
        start = offsets.token_offset(*token.start)
        end = offsets.token_offset(*token.end)
        while start > 0 and text[start - 1] in " \t":
            start -= 1
        spans.append((start, end))

    return spans


_DESIGN_NOTES = """
# collect_comment_spans — The Tokenizer Part of the Comment Steps

## Purpose
`python_comment_spans` and `remove_python_comments` run it under
`guarded_parse`. The latter needs to tell "no comment" from "not readable",
which an empty list from the public function cannot say.

## Raises
It lets the errors of the tokenizer through; the guard turns them into the card.
"""
