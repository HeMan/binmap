import pathlib
import runpy

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent


@pytest.fixture
def setup_arguments(monkeypatch):
    """The arguments setup.py passes to setuptools.setup()."""
    # Run setup.py with setuptools.setup() replaced, so its arguments can be
    # inspected without building anything.
    setuptools = pytest.importorskip("setuptools")
    arguments = {}
    monkeypatch.setattr(setuptools, "setup", lambda **kwargs: arguments.update(kwargs))
    monkeypatch.chdir(ROOT)  # find_packages() searches the current directory

    runpy.run_path(str(ROOT / "setup.py"), run_name="__main__")
    return arguments


def test_only_binmap_is_packaged(setup_arguments):
    assert sorted(setup_arguments["packages"]) == ["binmap"]
    # py.typed (PEP 561) tells type checkers to use binmap's annotations
    assert setup_arguments["package_data"] == {"binmap": ["py.typed"]}
    assert (ROOT / "binmap" / "py.typed").is_file()


def test_metadata_links_and_license(setup_arguments):
    # PyPI shows the license and these links in the project's sidebar
    assert setup_arguments["license_expression"] == "MIT"
    assert (ROOT / "LICENSE.txt").is_file()
    assert set(setup_arguments["project_urls"]) == {
        "Documentation",
        "Changelog",
        "Source",
        "Issues",
        "Agent Skill",
    }
    assert "Typing :: Typed" in setup_arguments["classifiers"]
