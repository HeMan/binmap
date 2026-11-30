import doctest

import pytest

import binmap
from binmap import st, types

# help(), editors and AI assistants show the package's docstrings, so the
# module and the class everyone subclasses must show how to use them.
DOCUMENTED = [binmap, binmap.BinmapDataclass]


@pytest.mark.parametrize("obj", DOCUMENTED, ids=lambda obj: obj.__name__)
def test_docstring_has_examples(obj):
    assert doctest.DocTestParser().get_examples(obj.__doc__ or "")


@pytest.mark.parametrize("module", [binmap, types, st], ids=lambda m: m.__name__)
def test_docstring_examples(module):
    # An empty namespace for each docstring, so every example includes its own
    # imports and works when it's copied.
    tests = doctest.DocTestFinder().find(module, globs={})
    runner = doctest.DocTestRunner()
    output = []
    for test in tests:
        runner.run(test, out=output.append)
    assert runner.failures == 0, "".join(output)
