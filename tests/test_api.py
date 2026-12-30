from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from pytest_robotframework import keyword

if TYPE_CHECKING:
    from collections.abc import Generator


def test_keyword_decorator_rejects_generator_function() -> None:
    def sample_generator() -> Generator[str, None, None]:
        yield "value"

    with pytest.raises(TypeError, match="generator"):
        _ = keyword(sample_generator)  # pyright:ignore[reportDeprecated] # ty:ignore[deprecated] # pyrefly:ignore[deprecated]

    with pytest.raises(TypeError, match="generator"):
        _ = keyword()(sample_generator)  # ty:ignore[deprecated] # pyrefly:ignore[deprecated]
