"""
CHANGELOG.rst tells users what changed in each release and how to upgrade.

Its examples must run, and its newest entry must match the version in setup.py:
bump2version turns "X.Y.Z (unreleased)" into "X.Y.Z (<date>)" as it sets setup.py
to its new version, so a bump that doesn't match the changelog fails here.
"""

import doctest
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHANGELOG = ROOT / "CHANGELOG.rst"

# A release heading: "2.0.0 (unreleased)" or "2.0.0 (2026-12-01)"
HEADING = re.compile(r"^(\d+\.\d+\.\d+) \((unreleased|\d{4}-\d{2}-\d{2})\)$", re.M)


def _version(text):
    return tuple(int(part) for part in text.split("."))


def _setup_version():
    setup = (ROOT / "setup.py").read_text(encoding="utf-8")
    match = re.search(r'^\s*version="([^"]+)",$', setup, re.M)
    assert match, "setup.py has no version"
    return _version(match.group(1))


def _releases():
    """(version, date or "unreleased") for each release heading, in file order."""
    text = CHANGELOG.read_text(encoding="utf-8")
    return [(_version(version), when) for version, when in HEADING.findall(text)]


def test_newest_entry_matches_setup_version():
    releases = _releases()
    assert releases, "CHANGELOG.rst has no release headings"
    version, when = releases[0]
    if when == "unreleased":
        assert version > _setup_version(), "an unreleased entry needs a new version"
    else:
        assert version == _setup_version(), "the released entry must match setup.py"


def test_only_the_newest_entry_is_unreleased():
    # bump2version replaces every "(unreleased)" in the file with the date
    assert CHANGELOG.read_text(encoding="utf-8").count("(unreleased)") <= 1
    assert all(when != "unreleased" for _, when in _releases()[1:])


def test_releases_are_newest_first():
    versions = [version for version, _ in _releases()]
    assert versions == sorted(versions, reverse=True)


def test_changelog_examples():
    # An empty namespace, so the examples include their own imports
    text = CHANGELOG.read_text(encoding="utf-8")
    test = doctest.DocTestParser().get_doctest(
        text, {}, "CHANGELOG.rst", str(CHANGELOG), 0
    )
    output = []
    result = doctest.DocTestRunner().run(test, out=output.append)
    assert result.attempted > 0
    assert result.failed == 0, "".join(output)
