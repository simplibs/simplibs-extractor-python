from simplibs.actions import Action
from simplibs.extractor_python import tidy_python_whitespace
from simplibs.extractor_python.actions import TidyPythonWhitespace

TEXT = 'a = 1\n\n\n\ns = """\n\n\n"""\n'


def test_is_an_action_over_the_function() -> None:
    assert isinstance(TidyPythonWhitespace(), Action)
    assert TidyPythonWhitespace()(TEXT) == tidy_python_whitespace(TEXT)
    assert TidyPythonWhitespace(keep_blank_lines=False)(TEXT) == tidy_python_whitespace(TEXT, keep_blank_lines=False)
