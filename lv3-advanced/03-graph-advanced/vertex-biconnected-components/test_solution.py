import random
from itertools import combinations

import pytest

from tools.loader import load_solution

s = load_solution(__file__)


def test_blocks_by_vertex_deletion():
    # 두 간선은 어느 한 정점을 지워도 남은 끝점끼리 연결될 때 같은 블록이다.
    rng = random.Random(2111)
    for n in range(2, 9):
        for _ in range(30):
            edges = rng.choices(list(combinations(range(n), 2)), k=rng.randrange(14))
            parts = s.blocks(n, edges)
            assert sorted(i for part in parts for i in part) == list(range(len(edges)))
            labels = []
            for skip in range(n):
                ids = list(range(n))
                for u, v in edges:
                    if skip not in (u, v):
                        ids = [ids[u] if x == ids[v] else x for x in ids]
                labels.append([ids[v if u == skip else u] for u, v in edges])
            for a, b in combinations(range(len(edges)), 2):
                same = all(label[a] == label[b] for label in labels)
                assert same == any(a in p and b in p for p in parts)


def test_chain_and_loops():
    assert len(s.blocks(5000, [(i, i + 1) for i in range(4999)])) == 4999
    with pytest.raises(ValueError):
        s.blocks(1, [(0, 0)])
