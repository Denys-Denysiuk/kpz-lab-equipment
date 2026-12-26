"""Тести до фрагментів: імена функцій і порядок параметрів не змінюйте."""

import fragments
import pytest


@pytest.mark.parametrize(
    ("ratings", "activity", "expected"),
    [
        ([45, 45], False, 1000),
        ([40, 40], True, 1000),
        ([40, 40], False, 500),
        ([39, 40], True, 0),
        ([50, 29, 50, 50, 50], True, 0),
    ],
)
def test_bonus(ratings, activity, expected):
    assert fragments.bonus(ratings, activity) == expected
    