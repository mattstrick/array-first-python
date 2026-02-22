"""Tests for array_first.first (mirroring js-array-first-clone behavior)."""

import pytest
from array_first import first


def test_returns_first_element():
    assert first(["a", "b", "c", "d", "e", "f"]) == "a"


def test_returns_first_element_when_n_is_1():
    assert first(["a", "b", "c", "d", "e", "f"], 1) == "a"


def test_returns_first_n_elements():
    assert first(["a", "b", "c", "d", "e", "f"], 3) == ["a", "b", "c"]


def test_returns_none_for_empty_list():
    assert first([]) is None


def test_raises_if_not_list():
    with pytest.raises(TypeError, match="array-first expects a list"):
        first(None)
    with pytest.raises(TypeError, match="array-first expects a list"):
        first("not a list")
    with pytest.raises(TypeError, match="array-first expects a list"):
        first((1, 2, 3))


def test_n_not_a_number_treated_as_one():
    assert first(["a", "b", "c"], "x") == "a"


def test_n_less_than_one_treated_as_one():
    assert first(["a", "b", "c"], 0) == "a"


def test_take_fewer_when_n_exceeds_length():
    assert first(["a", "b"], 10) == ["a", "b"]
