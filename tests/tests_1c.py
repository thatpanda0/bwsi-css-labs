"""
tests_1c.py

This module contains unit tests for the max_subarray_sum function defined in lab_1c.py.
"""

import pytest
from labs.lab_1.lab_1c import max_subarray_sum

def test_max_subarray_sum():
    # Samples from LeetCode
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray_sum([5, 4, -1, 7, 8]) == 23

    # Single element cases
    assert max_subarray_sum([1]) == 1
    assert max_subarray_sum([0]) == 0
    assert max_subarray_sum([-5]) == -5

    # Two element cases
    assert max_subarray_sum([1, 2]) == 3
    assert max_subarray_sum([-2, 1]) == 1
    assert max_subarray_sum([1, -2]) == 1
    assert max_subarray_sum([-1, -2]) == -1

    # All positive / all negative / all zero
    assert max_subarray_sum([1, 2, 3, 4, 5]) == 15
    assert max_subarray_sum([-2, -3, -1, -5]) == -1
    assert max_subarray_sum([-1, -2, -3]) == -1  # Max at start
    assert max_subarray_sum([-3, -2, -1]) == -1  # Max at end
    assert max_subarray_sum([0, 0, 0, 0]) == 0

    # Zeros mixed with negatives and positives
    assert max_subarray_sum([-2, 0, -1]) == 0
    assert max_subarray_sum([-2, -1, 0]) == 0
    assert max_subarray_sum([0, -1, -2]) == 0
    assert max_subarray_sum([0, 1, 0, 2, 0]) == 3

    # Position of the maximum subarray
    assert max_subarray_sum([5, 4, -10, 2, 1]) == 9        # At the start
    assert max_subarray_sum([-5, -1, 4, 3]) == 7            # At the end
    assert max_subarray_sum([-10, 2, 3, -1, 4, -10]) == 8   # In the middle
    assert max_subarray_sum([-100, 5, -100]) == 5           # Single element peak

    # Kadane's reset boundaries (bridging vs. resetting)
    assert max_subarray_sum([5, -2, 5]) == 8   # Running sum stays positive (bridge)
    assert max_subarray_sum([5, -5, 6]) == 6   # Running sum hits exactly zero
    assert max_subarray_sum([5, -6, 6]) == 6   # Running sum goes negative (reset)

    # Alternating signs & ties
    assert max_subarray_sum([1, -1, 1, -1, 1]) == 1
    assert max_subarray_sum([-1, 2, -1, 2, -1]) == 3
    assert max_subarray_sum([3, -10, 3]) == 3
    assert max_subarray_sum([1, 2, -10, 3]) == 3

    # Classic mixed case
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6

    # Large values
    assert max_subarray_sum([10**9, 10**9, -1, 10**9]) == 2999999999
    assert max_subarray_sum([-10**9, -10**9]) == -10**9


if __name__ == "__main__":
    pytest.main()