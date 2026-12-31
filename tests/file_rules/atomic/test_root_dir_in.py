from pathlib import Path
import pytest
from simplibs.extractor_python.file_rules.atomic import root_dir_in


@pytest.mark.parametrize(("path", "expected"), [("out/a.py", True), ("out/x/a.py", True), ("x/out/a.py", False), ("out", False), ("a.py", False)])
def test_only_the_first_folder_counts(path: str, expected: bool) -> None:
    assert root_dir_in(("out",)).is_valid(Path(path)) is expected
