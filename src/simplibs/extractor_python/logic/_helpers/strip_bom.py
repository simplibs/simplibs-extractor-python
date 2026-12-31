def strip_bom(text: str) -> str:
    """Take the byte order mark off the start of a text.

    Args:
        text: A source as it came.

    Returns:
        The text without a leading `U+FEFF`; the very same text if there is none.
    """

    # 1. Only at the start: anywhere else it is a character of the source
    return text.removeprefix("\ufeff")


_DESIGN_NOTES = """
# strip_bom — A Mark Python Does Not Read in a String

## Purpose
A file read with `utf-8` instead of `utf-8-sig` keeps the byte order mark, and
`ast.parse` refuses a string that starts with it. The extractor never hands one
over; a caller of the plain functions may.

## A Failed Step Returns the Original
The steps parse the stripped text, but with `on_error="keep"` they return what
they were given, mark included.
"""
