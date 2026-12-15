import pytest

from modules.page_replacement import simulate_page_replacement


REFERENCE_STRING = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]


def test_fifo():
    result = simulate_page_replacement(
        REFERENCE_STRING, 3, "FIFO"
    )
    assert result["faults"] == 10
    assert result["hits"] == 3


def test_lru():
    result = simulate_page_replacement(
        REFERENCE_STRING, 3, "LRU"
    )
    assert result["faults"] == 9
    assert result["hits"] == 4


def test_optimal():
    result = simulate_page_replacement(
        REFERENCE_STRING, 3, "OPTIMAL"
    )
    assert result["faults"] == 7
    assert result["hits"] == 6


def test_invalid_frame_count():
    with pytest.raises(ValueError):
        simulate_page_replacement(REFERENCE_STRING, 0, "FIFO")


def test_invalid_algorithm():
    with pytest.raises(ValueError):
        simulate_page_replacement(REFERENCE_STRING, 3, "RANDOM")


def test_all_pages_same():
    result = simulate_page_replacement([1, 1, 1, 1], 3, "FIFO")
    assert result["faults"] == 1
    assert result["hits"] == 3


def test_empty_reference_string():
    result = simulate_page_replacement([], 3, "FIFO")
    assert result["faults"] == 0
    assert result["hits"] == 0