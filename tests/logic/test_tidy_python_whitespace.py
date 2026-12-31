from collections.abc import Callable
import ast
import pytest
from simplibs.exception import ParamError, ValidationError
from simplibs.text.presets import CLEANUP_WHITESPACE, COMPACT
from simplibs.extractor_python import tidy_python_whitespace

PLAIN = "\n\nx = 1   \n\n\n\ny = 2\n\n"
STRINGS = 'a = """one   \n\n\n\ntwo  \n"""\n\n\n\nb = f"""{a}   \n\n{f"{a}"}\n"""   \n'


def test_outside_strings_it_cleans_like_the_general_presets() -> None:
    assert tidy_python_whitespace(PLAIN) == CLEANUP_WHITESPACE(PLAIN)
    assert tidy_python_whitespace(PLAIN, keep_blank_lines=False) == COMPACT(PLAIN)


@pytest.mark.parametrize("keep", [True, False])
def test_the_strings_keep_their_values(keep: bool) -> None:
    result = tidy_python_whitespace(STRINGS, keep_blank_lines=keep)
    assert ast.dump(ast.parse(result)) == ast.dump(ast.parse(STRINGS))
    assert result != STRINGS


def test_a_blank_line_after_a_backslash_stays() -> None:
    text = "x = 1 \\\n\ny = 2\n"
    ast.parse(tidy_python_whitespace(text, keep_blank_lines=False))


def test_a_byte_order_mark_is_taken_off() -> None:
    assert tidy_python_whitespace("\ufeffx = 1\n") == tidy_python_whitespace("x = 1\n")


def test_an_unreadable_text() -> None:
    with pytest.raises(ParamError):
        tidy_python_whitespace("x = (\n")
    assert tidy_python_whitespace("x = (   \n", on_error="keep") == "x = (   \n"


@pytest.mark.parametrize("call", [lambda: tidy_python_whitespace(5), lambda: tidy_python_whitespace("", keep_blank_lines=1)])
def test_wrong_arguments(call: Callable[..., object]) -> None:
    with pytest.raises(ValidationError):
        call()
