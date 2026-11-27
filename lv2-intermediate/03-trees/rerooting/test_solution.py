import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def test_against_all_pairs_shortest_paths():
    rng = random.Random(7812)
    for _ in range(180):
        n = rng.randint(1, 10)
        labels = list(range(n))
        rng.shuffle(labels)
        edges = [(labels[i], labels[rng.randrange(i)], rng.randrange(8)) for i in range(1, n)]
        rng.shuffle(edges)
        distances = [[float("inf")] * n for _ in range(n)]
        for i in range(n):
            distances[i][i] = 0
        for u, v, length in edges:
            distances[u][v] = distances[v][u] = length
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    distances[i][j] = min(distances[i][j], distances[i][k] + distances[k][j])
        assert solution.distance_sums(n, edges) == [sum(row) for row in distances]


def test_single_vertex_and_weighted_example():
    assert solution.distance_sums(1, []) == [0]
    edges = [(0, 1, 2), (1, 2, 1), (1, 3, 3)]
    assert solution.distance_sums(4, edges) == [10, 6, 8, 12]


def test_long_chain_uses_no_recursion():
    n = 12_345
    edges = [(i - 1, i, 1) for i in range(1, n)]
    sums = solution.distance_sums(n, edges)
    assert sums[0] == sums[-1] == n * (n - 1) // 2
    middle = n // 2
    assert sums[middle] == middle * (middle + 1)


@pytest.mark.parametrize("n, edges", [(0, []), (2, []), (2, [(0, 2, 1)]),
                                      (2, [(0, 1, -2)]), (3, [(0, 1, 1), (0, 1, 1)])])
def test_invalid_tree(n, edges):
    with pytest.raises(ValueError):
        solution.distance_sums(n, edges)


def test_main_multiple_cases(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("4\n0 1 2\n1 2 1\n1 3 3\n1\n0\n"))
    solution.main()
    assert capsys.readouterr().out == "6\n0\n"
