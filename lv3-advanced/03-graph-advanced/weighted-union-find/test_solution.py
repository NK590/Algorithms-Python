"""간선에 차이를 적은 독립 그래프의 경로 합과 유니온 파인드를 비교한다."""
from collections import deque
import io
import random

from tools.loader import load_solution

solution = load_solution(__file__)


def graph_difference(edges, a, b):
    queue = deque([(a, 0)])
    seen = {a}
    while queue:
        u, gap = queue.popleft()
        if u == b:
            return gap
        for v, w in edges[u]:
            if v not in seen:
                seen.add(v)
                queue.append((v, gap + w))
    return None


def test_signed_constraints_against_bfs_with_rejected_measurements():
    rng = random.Random(3830)
    for n in range(1, 20):
        uf = solution.WeightedUnionFind(n)
        edges = [[] for _ in range(n)]
        for _ in range(100):
            a, b = rng.randrange(n), rng.randrange(n)
            gap = graph_difference(edges, a, b)
            assert uf.difference(a, b) == gap
            new = gap if gap is not None and rng.random() < 0.5 else rng.randint(-5, 5)
            accepted = uf.constrain(a, b, new)
            assert accepted == (gap is None or gap == new)
            if gap is None:
                edges[a].append((b, new))
                edges[b].append((a, -new))
            assert uf.difference(b, a) == graph_difference(edges, b, a)


def test_offsets_when_root_orientation_reverses_and_path_is_compressed():
    uf = solution.WeightedUnionFind(6)
    assert uf.difference(0, 4) is None
    assert uf.constrain(0, 1, 7) and uf.constrain(2, 3, -2)
    assert uf.constrain(1, 3, 5)  # 경로 3 → 2 → 0
    assert uf.find(3) == (0, 12)
    assert (uf.parent[3], uf.delta[3]) == (0, 12)
    assert uf.constrain(4, 3, -1)  # 왼쪽 집합이 더 작아 반대 방향으로 붙인다.
    assert uf.difference(4, 0) == -13
    assert uf.constrain(5, 4, 0)
    assert uf.difference(5, 4) == 0
    assert not uf.constrain(5, 4, 1)
    assert uf.difference(5, 4) == 0


def test_boj_3830_sample(monkeypatch, capsys):
    sample = """2 2
! 1 2 1
? 1 2
2 2
! 1 2 1
? 2 1
4 7
! 1 2 100
? 2 3
! 2 3 100
? 2 3
? 1 3
! 4 3 150
? 4 1
0 0
"""
    monkeypatch.setattr("sys.stdin", io.StringIO(sample))
    solution.main()
    assert capsys.readouterr().out == "1\n-1\nUNKNOWN\n100\n200\n-50\n"
