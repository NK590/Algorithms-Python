import random
import pytest

from tools.loader import load_solution

s = load_solution(__file__)


def test_dynamic_forest_against_traversal():
    rng = random.Random(321)
    n = 24
    values = list(range(n))
    forest = s.EulerTourForest(values, seed=42)
    adj = [set() for _ in values]
    for _ in range(1200):
        u, v = rng.sample(range(n), 2)
        seen = {u}
        todo = [u]
        while todo:
            x = todo.pop()
            todo.extend(adj[x] - seen)
            seen.update(adj[x])
        assert forest.connected(u, v) == (v in seen)
        assert forest.component_sum(u) == sum(values[i] for i in seen)
        if rng.random() < .2:
            values[u] = rng.randint(-20, 20)
            forest.assign(u, values[u])
        elif v not in seen:
            forest.link(u, v)
            adj[u].add(v)
            adj[v].add(u)
        else:
            with pytest.raises(ValueError):
                forest.link(u, v)
            v = rng.choice(sorted(adj[u]))
            forest.cut(v, u)
            adj[u].remove(v)
            adj[v].remove(u)
            with pytest.raises(ValueError):
                forest.cut(u, v)
