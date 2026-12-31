from simplibs.extractor_python.logic._helpers import collect_comment_spans


def test_the_span_takes_the_blanks_in_front() -> None:
    text = "x = 1  # c\ny = '#'\n"
    assert [text[start:end] for start, end in collect_comment_spans(text)] == ["  # c"]
