import importlib
import tokenize
from types import SimpleNamespace
import pytest
from simplibs.extractor_python.logic._helpers import find_string_spans

# The module itself: the package shows the function under the same name
MODULE = importlib.import_module("simplibs.extractor_python.logic._helpers.find_string_spans")


def test_every_literal_with_its_prefix_and_quotes() -> None:
    text = 'a = r"x" + b\'y\' + f"{a + "" if a else 1:>3}"  # "no"\n'.replace('a + ""', "a + ''")
    found = [text[start:end] for start, end in find_string_spans(text)]
    assert found == ['r"x"', "b'y'", 'f"{a + \'\' if a else 1:>3}"']


def test_a_string_split_into_several_tokens_is_one_span(monkeypatch: pytest.MonkeyPatch) -> None:
    # The tokens of a nested f-string written by hand, because Python 3.11 has no such tokens
    opening, closing = -1, -2
    text = 'f"{f\'a\'}"\n'
    tokens = [
        SimpleNamespace(type=opening, start=(1, 0), end=(1, 2)),
        SimpleNamespace(type=opening, start=(1, 3), end=(1, 5)),
        SimpleNamespace(type=tokenize.STRING, start=(1, 5), end=(1, 6)),
        SimpleNamespace(type=closing, start=(1, 6), end=(1, 7)),
        SimpleNamespace(type=closing, start=(1, 8), end=(1, 9)),
    ]
    monkeypatch.setattr(MODULE, "_OPENING", {opening})
    monkeypatch.setattr(MODULE, "_CLOSING", {closing})
    monkeypatch.setattr(MODULE, "tokenize", SimpleNamespace(STRING=tokenize.STRING, generate_tokens=lambda readline: tokens))

    assert find_string_spans(text) == [(0, 9)]
