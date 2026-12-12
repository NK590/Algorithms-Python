import random
from functools import cache
from itertools import combinations

from tools.loader import load_solution

s = load_solution(__file__)


def check(n, edges):
    weights = {}
    for i, j, w in edges:
        weights[i, j] = weights[j, i] = max(w, weights.get((i, j), 0))

    @cache
    def best(vertices):
        if not vertices:
            return 0
        u, *rest = vertices
        result = best(tuple(rest))
        for i, v in enumerate(rest):
            result = max(result, weights.get((u, v), 0) + best(tuple(rest[:i] + rest[i+1:])))
        return result

    score, mate = s.max_weight_matching(n, edges)
    assert all(j == -1 or (i != j and mate[j] == i) for i, j in enumerate(mate))
    assert score == sum(weights[u, v] for u, v in enumerate(mate) if v > u)
    assert score == best(tuple(range(n))), edges


def test_matching_against_subsets():
    rng = random.Random(15741)
    for n in range(12):
        for _ in range(60):
            check(n, [(u, v, rng.randint(-2, 20)) for u, v in combinations(range(n), 2)
                      if rng.random() < 0.7])


def test_weight_before_size_and_parallel_edges():
    check(4, [(0, 0, 99), (1, 2, 5), (0, 1, 3), (2, 3, 3), (2, 1, 8)])
    check(6, [(0, 1, 10), (1, 2, 10), (0, 2, 10), (0, 3, 6), (1, 4, 6), (2, 5, 6)])


def test_dual_certificate():
    # 부분집합 DP가 비싼 크기에서는 모든 간선의 쌍대 제약과 목적함수 일치를 검사한다.
    rng = random.Random(201)
    n = 39
    for _ in range(12):
        weights = {e: rng.randint(1, 10**25) for e in combinations(range(n), 2)
                   if rng.random() < 0.45}
        solver = s._Search(n, weights)
        while solver.stage():
            pass
        assert min(solver.y) >= 0
        bound = sum(solver.y)
        price = {(u, v): solver.y[u] + solver.y[v] for u, v in weights}
        todo = list(set(solver.top))
        while todo:
            block = todo.pop()
            assert block.z >= 0
            todo.extend(block.children)
            bound += block.z * (len(block.vertices) // 2)
            for edge in combinations(sorted(block.vertices), 2):
                if edge in price:
                    price[edge] += block.z
        assert all(price[e] >= 2 * w for e, w in weights.items())
        assert all(j == -1 or solver.mate[j] == i for i, j in enumerate(solver.mate))
        assert bound == sum(2 * weights[u, v] for u, v in enumerate(solver.mate) if u < v)
