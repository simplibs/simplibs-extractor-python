import importlib
import typing
from pathlib import Path

import pytest

PACKAGE_NAME = "extractor_python"  # the part after `simplibs.`, filled in by the generator

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

# The public names, written out by hand and grouped by what they are. Adding or removing one is a decision.
EXPECTED: set[str] = {
    # steps
    "python_comment_spans",
    "python_outline",
    "remove_python_comments",
    "remove_python_decorators",
    "remove_python_docstrings",
    "remove_python_imports",
    "tidy_python_whitespace",
    # add-on of the extractor
    "register_all",
    # types
    "OnError",
}

# The sub-packages of the root: besides the public names the package shows only these.
SUBPACKAGES: set[str] = {"annotations", "constants", "file_rules", "logic", "actions", "presets", "profiles", "plugin"}

STEPS = (
    "python_comment_spans",
    "python_outline",
    "remove_python_comments",
    "remove_python_decorators",
    "remove_python_docstrings",
    "remove_python_imports",
    "tidy_python_whitespace",
)

# Names that must be of the right kind.
CALLABLES: tuple[str, ...] = (*STEPS, "register_all")

# The sub-packages that have an `__all__` of their own.
DOMAINS: dict[str, set[str]] = {
    "actions": {
        "PythonOutline",
        "RemovePythonComments",
        "RemovePythonDecorators",
        "RemovePythonDocstrings",
        "RemovePythonImports",
        "TidyPythonWhitespace",
    },
    "file_rules": {
        "DOT_NAME",
        "INIT_NAME",
        "IN_DUNDER_DIR",
        "MAIN_NAME",
        "OUTPUT_DIRS",
        "VCS_DIRS",
        "VENV_DIRS",
        "PYTHON_BASE",
        "PYTHON_CONFIG",
        "PYTHON_STRICT_EXCLUDE",
        "PYTHON_TESTS",
        "build_python_base",
    },
    "presets": {
        "PYTHON_CLEAN",
        "PYTHON_NO_IMPORTS",
    },
    "profiles": {
        "PYTHON_CODE_CLEAN",
        "PYTHON_CODE_NO_IMPORTS",
        "PYTHON_DATA_ALL",
        "PYTHON_OUTLINE",
        "PYTHON_PROFILES",
        "PYTHON_SRC_CLEAN",
    },
}

# The names of the root that are the very objects of a sub-package.
ORIGINS: dict[str, str] = {
    **dict.fromkeys(STEPS, "logic"),
    "register_all": "plugin",
    "OnError": "annotations",
}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()


def test_on_error_is_the_two_agreed_words() -> None:
    assert typing.get_args(package.OnError) == ("raise", "keep")


def test_the_root_does_not_re_export_the_domains() -> None:
    assert set().union(*DOMAINS.values()) & set(package.__all__) == set()


def test_no_two_domains_share_a_name() -> None:
    names = [name for domain in DOMAINS.values() for name in domain]
    assert len(names) == len(set(names))
