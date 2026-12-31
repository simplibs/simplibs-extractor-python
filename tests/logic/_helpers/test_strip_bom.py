from simplibs.extractor_python.logic._helpers import strip_bom


def test_only_a_leading_mark_goes() -> None:
    assert strip_bom("\ufeffx") == "x"
    assert strip_bom("x\ufeff") == "x\ufeff"
    assert strip_bom("") == ""
