"""조상 체인을 직접 따라간 결과와 임의의 업데이트를 대조한다."""
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def test_random_tree_intervals_and_updates():
    rng = random.Random(14268)
    for n in range(1, 44):
        order = list(range(n))
        rng.shuffle(order)
        parent = {order[0]: None}
        children = [[] for _ in range(n)]
        for i in range(1, n):
            boss = rng.choice(order[:i])
            parent[order[i]] = boss
            children[boss].append(order[i])
        ancestors = []
        for vertex in range(n):
            chain = set()
            while vertex is not None:
                chain.add(vertex)
                vertex = parent[vertex]
            ancestors.append(chain)
        values = solution.SubtreeAddPointQuery(children, order[0])
        assert sorted(values.tin) == list(range(n))
        expected = [0] * n
        for v in order:
            for x in range(n):
                assert (v in ancestors[x]) == (values.tin[v] <= values.tin[x] < values.tout[v])
            delta = rng.randint(-100, 100)
            values.add_subtree(v, delta)
            for x in range(n):
                if v in ancestors[x]:
                    expected[x] += delta
                assert values.value(x) == expected[x]


def test_chain_deeper_than_recursive_dfs_and_full_interval():
    n = 10000
    tree = solution.SubtreeAddPointQuery([[i + 1] for i in range(n - 1)] + [[]])
    tree.add_subtree(0, 5)
    tree.add_subtree(n - 1, -7)
    assert (tree.tin[-1], tree.tout[0], tree.tout[-1]) == (n - 1, n, n)
    assert (tree.value(0), tree.value(n - 1)) == (5, -2)


@pytest.mark.parametrize("children", [[], [[1], [0]], [[], []], [[-1]], [[2], []]])
def test_rejects_invalid_rooted_tree(children):
    with pytest.raises(ValueError):
        solution.subtree_intervals(children)


def test_boj_14268_sample(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("5 5\n-1 1 2 3 4\n1 2 2\n1 3 4\n1 5 6\n2 5\n2 3\n"))
    solution.main()
    assert capsys.readouterr().out == "12\n6\n"
