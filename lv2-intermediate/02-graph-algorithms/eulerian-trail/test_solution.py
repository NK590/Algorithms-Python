"""작은 다중 그래프에서 간선 순서를 전수 탐색한 결과와 비교한다."""
from collections import Counter
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def brute_exists(n, edges, directed):
    def walk(vertex, used):
        if len(used) == len(edges):
            return True
        for i, (u, v) in enumerate(edges):
            if i in used:
                continue
            if u == vertex and walk(v, used | {i}):
                return True
            if not directed and v == vertex and u != v and walk(u, used | {i}):
                return True
        return False

    return not edges or any(walk(start, set()) for start in range(n))


@pytest.mark.parametrize("directed", [False, True])
def test_matches_exhaustive_edge_orders(directed):
    rng = random.Random(3485)
    for _ in range(250):
        n = rng.randrange(1, 6)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randrange(8))]
        path = solution.euler_trail(n, edges, directed=directed)
        assert (path is not None) == brute_exists(n, edges, directed), edges
        if path is not None:
            actual = list(zip(path, path[1:]))
            assert len(path) == len(edges) + 1
            if directed:
                assert Counter(actual) == Counter(edges)
            else:
                assert Counter(tuple(sorted(pair)) for pair in actual) == Counter(
                    tuple(sorted(pair)) for pair in edges
                )


@pytest.mark.parametrize("directed", [False, True])
def test_disconnected_even_with_balanced_degrees(directed):
    assert solution.euler_trail(2, [(0, 0), (1, 1)], directed=directed) is None
    assert solution.euler_trail(5, [(3, 3), (3, 3)], directed=directed) == [3, 3, 3]


def test_empty_and_open_trail():
    assert solution.euler_trail(0, []) == []
    assert solution.euler_trail(4, []) == [0]
    assert solution.euler_trail(3, [(1, 2), (0, 1)], directed=True) == [0, 1, 2]
    assert solution.euler_trail(3, [(0, 1), (1, 0), (0, 2)], directed=True) == [0, 1, 0, 2]


def test_long_chain_uses_iterative_stack():
    n = 50_000
    edges = [(v, v + 1) for v in range(n - 1)]
    assert solution.euler_trail(n, edges) == list(range(n))


def test_cli_word_cases(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("2\n3\nab\nba\nac\n2\naa\nbb\n"))
    solution.main()
    assert capsys.readouterr().out.splitlines() == [
        "Ordering is possible.",
        "The door cannot be opened.",
    ]
