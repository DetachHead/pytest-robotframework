# Postponed annotations mask this issue on Python 3.14+.
# https://github.com/DetachHead/pytest-robotframework/issues/371
# ruff: file-ignore[missing-required-import]

from robot.libraries.BuiltIn import BuiltIn

from pytest_robotframework import keyword
from pytest_robotframework._internal.robot.utils import run_keyword


@keyword
class Foo:
    asdf: int = 1


@keyword
class CheckNumber:
    expected: int = 42

    def __init__(self, value: int) -> None:
        assert value == self.expected


def test_foo():
    BuiltIn().import_library(__name__)
    assert Foo().asdf == 1
    run_keyword("Check Number", "42")
