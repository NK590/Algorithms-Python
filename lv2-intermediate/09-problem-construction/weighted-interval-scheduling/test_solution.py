"""예제와 경계 검증, 모든 부분집합의 양립 여부를 이용한 독립 비교."""
from itertools import combinations
from pathlib import Path
import random
import subprocess
import sys

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def exhaustive_value(intervals):
    best = 0
    for size in range(1, len(intervals) + 1):
        for subset in combinations(intervals, size):
            if all(a[1] <= b[0] or b[1] <= a[0] for a, b in combinations(subset, 2)):
                best = max(best, sum(item[2] for item in subset))
    return best


def verify_schedule(intervals, expected):
    value, selected = solution.weighted_interval_schedule(intervals)
    assert value == expected
    assert len(selected) == len(set(selected))
    chosen = [intervals[i] for i in selected]
    assert all(a[1] <= b[0] for a, b in zip(chosen, chosen[1:]))
    assert sum(item[2] for item in chosen) == value


@pytest.mark.parametrize(("intervals", "expected"), [
    ([], 0),
    ([(0, 2, 4), (2, 4, 4), (0, 4, 9)], 9),
    ([(0, 2, 4), (2, 4, 4), (0, 4, 7)], 8),
    ([(1, 5, 3), (1, 5, 5), (1, 5, 5)], 5),
    ([(6, 9, 2), (2, 6, 3), (-3, 2, 2)], 7),
    ([(3, 4, -1), (0, 3, 0)], 0),
])
def test_bounds_and_choices(intervals, expected):
    verify_schedule(intervals, expected)


@pytest.mark.parametrize("invalid", [(6, 5, 2), (5, 5, 1)])
def test_duration_must_be_positive(invalid):
    with pytest.raises(ValueError):
        solution.weighted_interval_schedule([invalid])


def test_random_small_against_all_subsets():
    rng = random.Random(19623)
    for _ in range(300):
        intervals = []
        for _ in range(rng.randrange(10)):
            start = rng.randrange(-4, 9)
            intervals.append((start, start + rng.randint(1, 6), rng.randrange(-2, 12)))
        verify_schedule(intervals, exhaustive_value(intervals))


@pytest.mark.parametrize(("data", "expected"), [
    ("5\n10 50 50\n30 60 60\n20 120 100\n80 100 50\n110 140 70\n", "180\n"),
    ("5\n10 20 50\n30 60 60\n25 70 100\n80 90 50\n11 100 70\n", "200\n"),
])
def test_boj_19623_official_examples(data, expected):
    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("solution.py"))],
        input=data, text=True, capture_output=True, check=True,
    )
    assert result.stdout == expected
