"""완전 탐색과 비교하며 중복점, 분할선, 큰 정수 좌표를 검증한다."""
import io
from itertools import combinations
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def brute_force(points):
    return min((x - u) ** 2 + (y - v) ** 2
               for (x, y), (u, v) in combinations(points, 2))


def test_best_pair_crosses_split():
    points = [(0, 0), (4, 4), (5, 3), (9, 0)]
    assert solution.closest_pair_squared(points) == 2


def test_duplicate_and_collinear_points():
    assert solution.closest_pair_squared([(2, 1), (3, 3), (2, 1)]) == 0
    assert solution.closest_pair_squared([(2, y) for y in range(-200, 201, 4)]) == 16


def test_wide_integer_coordinates():
    big = 10**25
    assert solution.closest_pair_squared([(-big, -big), (big, big)]) == 8 * big**2


@pytest.mark.parametrize("points", [[], [(0, 0)]])
def test_pair_requires_two_input_points(points):
    with pytest.raises(ValueError):
        solution.closest_pair_squared(points)


def test_random_inputs_against_all_pairs():
    rng = random.Random(2261)
    for _ in range(300):
        points = [(rng.randint(-9, 9), rng.randint(-35, 35))
                  for _ in range(rng.randint(2, 35))]
        original = points.copy()
        assert solution.closest_pair_squared(points) == brute_force(points)
        assert points == original


def test_main(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("4\n0 0\n4 4\n5 3\n9 0\n"))
    solution.main()
    assert capsys.readouterr().out == "2\n"
