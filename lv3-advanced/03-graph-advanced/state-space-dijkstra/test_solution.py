"""작은 그래프에서 모든 단순 경로를 열거해 가장 비싼 도로들부터 포장한 답과 대조한다."""
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def enumerate_routes(n, roads, limit):
    graph = [[] for _ in range(n)]
    for a, b, time in roads:
        graph[a].append((b, time))
        graph[b].append((a, time))
    best = None

    def visit(city, seen, weights):
        nonlocal best
        if city == n - 1:
            ordered = sorted(weights, reverse=True)
            elapsed = sum(ordered[limit:])
            if best is None or elapsed < best:
                best = elapsed
            return
        for v, time in graph[city]:
            if v not in seen:
                visit(v, seen | {v}, weights + [time])

    visit(0, {0}, [])
    return best


def test_random_graphs_against_all_simple_paths():
    rng = random.Random(1162)
    for _ in range(140):
        n = rng.randint(1, 7)
        roads = [(u, v, rng.randint(0, 15)) for u in range(n)
                 for v in range(u + 1, n) if rng.random() < 0.42]
        limit = rng.randint(0, n + 1)
        assert solution.minimum_travel_time(n, roads, limit) == enumerate_routes(n, roads, limit)


def test_state_cannot_be_collapsed_by_city():
    roads = [(0, 1, 5), (1, 2, 100)]
    assert solution.minimum_travel_time(3, roads, 1) == 5
    assert solution.minimum_travel_time(3, roads, 0) == 105
    assert solution.minimum_travel_time(3, roads, 20000) == 0


def test_parallel_edges_zero_time_disconnected_and_invalid_input():
    assert solution.minimum_travel_time(3, [(0, 1, 0), (0, 1, 4), (1, 2, 3)], 0) == 3
    assert solution.minimum_travel_time(3, [(0, 1, 1)], 1) is None
    assert solution.minimum_travel_time(1, [], 5) == 0
    with pytest.raises(ValueError):
        solution.minimum_travel_time(2, [(0, 1, -1)], 1)
    with pytest.raises(ValueError):
        solution.minimum_travel_time(2, [], -1)


def test_boj_1162_sample(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("4 4 1\n1 2 10\n2 4 10\n1 3 1\n3 4 100\n"))
    solution.main()
    assert capsys.readouterr().out == "1\n"
