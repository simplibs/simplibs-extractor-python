from simplibs.extractor.exceptions import SimplibsExtractorError
from simplibs.text import Span
from simplibs.validate import validate_call
# Outers
from ..annotations import OnError
# Inners
from ._helpers import collect_comment_spans, guarded_parse, strip_bom


@validate_call(exception=SimplibsExtractorError)
def python_comment_spans(text: str, *, on_error: OnError = "raise") -> list[Span]:
    """Find the comments of a Python source.

    Args:
        text: The Python source.
        on_error: `"raise"` for a card when the text cannot be tokenized, `"keep"` for no spans.

    Returns:
        A span for each comment, from the blanks in front of it to the end of the comment.

    Raises:
        ParamError: The text cannot be tokenized and `on_error` is `"raise"`.
    """

    # 1. Tokenize under the guard
    source = strip_bom(text)
    spans = guarded_parse(source, on_error, collect_comment_spans)

    # 2. Positions count in the text as given; a text that could not be read has no spans
    shift = len(text) - len(source)
    return [(start + shift, end + shift) for start, end in spans or []]


_DESIGN_NOTES = """
# python_comment_spans — Comments Found by the Tokenizer

## Purpose
Where the comments are, as spans that `remove_spans` can cut.

## Why `tokenize` and Not a Regex
A `#` inside a string (`"a # b"`, `'''# not a comment'''`) is not a comment, and
telling the two apart is the tokenizer's job. A regex gets it wrong exactly in
the files where it matters.

## The Blanks in Front
`x = 1  # note` is cut to `x = 1`, not to `x = 1  `. A comment on a line of its
own is taken with its indentation, and the cut removes the empty line.

## Shebang and Coding Line
`#!/usr/bin/env python` and `# -*- coding: utf-8 -*-` are comments to the
tokenizer and go with the rest: the output is for reading, not for running.

## What It Needs
Only that the text can be TOKENIZED, not that it is valid Python 3: a file that
`ast` refuses may still have its comments found.
"""
