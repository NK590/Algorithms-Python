"""각 임계값에서 그래프를 직접 순회한 결과와 이분 탐색의 답을 비교한다."""
import io
import random

from tools.loader import load_solution

solution = load_solution(__file__)


def direct_search(n, edges, queries):
    answers = [(0, 1) if u == v else None for u, v in queries]
    for limit in sorted({weight for _, _, weight in edges}):
        adj = [[] for _ in range(n)]
        for u, v, weight in edges:
            if weight <= limit:
                adj[u].append(v)
                adj[v].append(u)
        for i, (start, end) in enumerate(queries):
            if answers[i] is not None:
                continue
            seen = {start}
            stack = [start]
            while stack:
                for v in adj[stack.pop()]:
                    if v not in seen:
                        seen.add(v)
                        stack.append(v)
            if end in seen:
                answers[i] = (limit, len(seen))
    return answers


def test_earliest_component_size_and_unreachable():
    edges = [(2, 3, 8), (1, 2, 5), (0, 1, 2)]
    queries = [(0, 1), (0, 2), (3, 0), (0, 4), (4, 4)]
    assert solution.first_connections(5, edges, queries) == [(2, 2), (5, 3), (8, 4), None, (0, 1)]


def test_equal_weights_contribute_to_full_component():
    edges = [(0, 1, 3), (1, 2, 3), (2, 0, 3), (2, 3, 3), (0, 0, 1)]
    assert solution.first_connections(4, edges, [(0, 1), (1, 3)]) == [(3, 4), (3, 4)]


def test_zero_events_and_zero_queries():
    assert solution.first_connections(2, [], [(0, 0), (0, 1)]) == [(0, 1), None]
    assert solution.first_connections(2, [(0, 1, 1)], []) == []


def test_random_graphs_against_threshold_search():
    rng = random.Random(1396)
    for _ in range(200):
        n = rng.randint(1, 9)
        edges = [(rng.randrange(n), rng.randrange(n), rng.randint(1, 7))
                 for _ in range(rng.randint(0, 18))]
        qs = [(u, v) for u in range(n) for v in range(n)]
        assert solution.first_connections(n, edges, qs) == direct_search(n, edges, qs)


def test_main(monkeypatch, capsys):
    text = "5 3\n1 2 2\n2 3 5\n3 4 8\n3\n1 3\n2 4\n1 5\n"
    monkeypatch.setattr("sys.stdin", io.StringIO(text))
    solution.main()
    assert capsys.readouterr().out == "5 3\n8 4\n-1\n"
