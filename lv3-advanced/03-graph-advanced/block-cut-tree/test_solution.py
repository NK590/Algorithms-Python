import random

from tools.loader import load_solution

s = load_solution(__file__)


def test_compare_with_search_after_deletion():
    rng = random.Random(120)
    for n in range(1, 11):
        for _ in range(15):
            edges = [rng.sample(range(n), 2) for _ in range(rng.randrange(2 * n))] if n > 1 else []
            tree = s.RemovalQueries(n, edges)
            for x in range(n):
                adj = [[] for _ in range(n)]
                for a, b in edges:
                    if x not in (a, b):
                        adj[a].append(b)
                        adj[b].append(a)
                for u in range(n):
                    seen = set() if u == x else {u}
                    todo = list(seen)
                    while todo:
                        for v in adj[todo.pop()]:
                            if v not in seen:
                                seen.add(v)
                                todo.append(v)
                    for v in range(n):
                        assert tree.connected_without(u, v, x) == (v in seen)
