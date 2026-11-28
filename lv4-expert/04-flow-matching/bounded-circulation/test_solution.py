"""작은 간선의 모든 정수 유량을 열거한 독립 판정과 보존식으로 복원 결과를 검증한다."""
import io
from itertools import product
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def net_supply(n, edges, flows):
    net = [0] * n
    for (u, v, _, _), flow in zip(edges, flows):
        net[u] += flow
        net[v] -= flow
    return net


def assert_feasible(supply, edges, flows):
    assert flows is not None and len(flows) == len(edges)
    assert all(lo <= value <= hi for (_, _, lo, hi), value in zip(edges, flows))
    assert net_supply(len(supply), edges, flows) == supply


def test_random_against_all_integer_flows():
    rng = random.Random(20135)
    for _ in range(260):
        n = rng.randrange(1, 6)
        edges = []
        for _ in range(rng.randrange(7)):
            lo = rng.randrange(3)
            edges.append((rng.randrange(n), rng.randrange(n), lo, lo + rng.randrange(3)))
        if rng.randrange(2):
            trial = [rng.randint(lo, hi) for _, _, lo, hi in edges]
            supply = net_supply(n, edges, trial)
        else:
            supply = [rng.randrange(-3, 4) for _ in range(n - 1)]
            supply.append(-sum(supply))
        possible = any(net_supply(n, edges, candidate) == supply for candidate in
                       product(*(range(lo, hi + 1) for _, _, lo, hi in edges)))
        answer = solution.feasible_flow(supply, edges)
        assert (answer is not None) == possible
        if possible:
            assert_feasible(supply, edges, answer)


def test_parallel_antiparallel_and_fixed_loop_recover_by_edge_id():
    edges = [(0, 1, 1, 1), (0, 1, 0, 3), (1, 0, 2, 2), (1, 1, 3, 3)]
    assert solution.feasible_flow([1, -1], edges) == [1, 2, 2, 3]


def test_impossible_supplies_and_empty_solution():
    assert solution.feasible_flow([0], []) == []
    assert solution.feasible_flow([1], []) is None
    assert solution.feasible_flow([1, -1], []) is None
    assert solution.feasible_flow([0, 0], [(0, 1, 1, 1)]) is None
    assert solution.feasible_flow([3, -3], [(0, 1, 0, 2)]) is None


@pytest.mark.parametrize("edge", [(0, 1, -1, 3), (0, 1, 3, 2), (1, 2, 0, 3)])
def test_invalid_edge(edge):
    with pytest.raises(ValueError):
        solution.feasible_flow([0, 0], [edge])


@pytest.mark.parametrize("fifth_upper,works", [(3, True), (2, False)])
def test_boj_20135_first_two_samples(monkeypatch, capsys, fifth_upper, works):
    supply = [-2, 2, -2, 2, -2, 2]
    edges = [(0, 1, 2, 4), (1, 2, 4, 6), (2, 3, 3, 5),
             (3, 4, 5, 7), (4, 5, 1, fifth_upper), (5, 0, 3, 5)]
    data = "6 6\n-2 2 -2 2 -2 2\n" + "".join(
        f"{u + 1} {v + 1} {lo} {hi}\n" for u, v, lo, hi in edges)
    monkeypatch.setattr("sys.stdin", io.StringIO(data))
    solution.main()
    answer = list(map(int, capsys.readouterr().out.splitlines()))
    if works:
        assert answer[0] == 1
        assert_feasible(supply, edges, answer[1:])
    else:
        assert answer == [-1]


@pytest.mark.parametrize("data,answer", [
    ("1 0\n0\n", "1\n"),
    ("1 0\n1\n", "-1\n"),
    ("5 5\n0 0 0 0 0\n1 2 0 0\n2 3 0 0\n3 4 0 0\n4 5 0 0\n5 1 0 0\n", "1\n0\n0\n0\n0\n0\n"),
])
def test_boj_20135_zero_flow_samples(monkeypatch, capsys, data, answer):
    monkeypatch.setattr("sys.stdin", io.StringIO(data))
    solution.main()
    assert capsys.readouterr().out == answer
