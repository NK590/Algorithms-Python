"""작은 볼록껍질의 모든 꼭짓점 쌍의 합을 다시 껍질로 만들어 독립적으로 비교한다."""
import io
from pathlib import Path
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


# 검산에서는 Lv3의 단조 체인 구현으로 점 집합의 볼록 껍질을 따로 계산한다.
repo = Path(__file__).resolve().parents[3]
convex_hull = load_solution(repo / "lv3-advanced/04-geometry/convex-hull/solution.py").convex_hull


def all_pair_oracle(a, b):
    return convex_hull((x + u, y + v) for x, y in a for u, v in b)


def test_parallel_edges_are_combined_and_output_starts_at_min_x():
    a = [(0, 0), (2, 0), (2, 1), (0, 1)]
    b = [(1, -2), (4, 1), (-1, 1)]
    assert solution.minkowski_sum(a, b) == all_pair_oracle(a, b)
    assert solution.minkowski_sum(a, a) == [(0, 0), (4, 0), (4, 2), (0, 2)]


def test_empty_singleton_and_segment():
    add = solution.minkowski_sum
    assert add([], [(0, 0)]) == []
    assert add([(2, 3)], [(4, 5)]) == [(6, 8)]
    assert add([(8, 2), (8, 2)], [(1, 2), (-2, -1)]) == [(6, 1), (9, 4)]
    assert add([(0, 0), (0, 2)], [(2, 0), (0, 0)]) == [(0, 0), (2, 0), (2, 2), (0, 2)]
    assert add([(0, 8), (0, 3), (0, -1)], [(0, 1), (0, 2)]) == [(0, 0), (0, 10)]


def test_clockwise_with_repeated_end_and_edge_points():
    a = [(-2, 1), (-2, 2), (2, 2), (2, 2), (2, 0), (0, 0), (-2, 0), (-2, 1)]
    b = [(-3, 0), (-1, -1), (1, 1)]
    assert solution.minkowski_sum(a, b) == all_pair_oracle(a, b)


def test_rejects_concave_boundary():
    with pytest.raises(ValueError):
        solution.minkowski_sum([(0, 0), (3, 0), (1, 1), (3, 3), (0, 3)], [(0, 0)])


def test_random_against_pair_sums_and_hull():
    rng = random.Random(2244)
    for _ in range(550):
        boundaries = []
        for _ in range(2):
            hull = convex_hull((rng.randrange(-20, 21), rng.randrange(-20, 21))
                               for _ in range(rng.randrange(1, 17)))
            start = rng.randrange(len(hull))
            hull = hull[start:] + hull[:start]
            if rng.randrange(2):
                hull.reverse()
            boundaries.append(hull)
        a, b = boundaries
        assert solution.minkowski_sum(a, b) == all_pair_oracle(a, b)


def test_main_official_sample(monkeypatch, capsys):
    text = "3 3\n0 0\n1 0\n1 1\n0 1\n0 0\n1 0\n"
    monkeypatch.setattr("sys.stdin", io.StringIO(text))
    solution.main()
    assert capsys.readouterr().out == "5\n0 0\n2 0\n2 1\n1 2\n0 1\n"
