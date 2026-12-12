import random

from tools.loader import load_solution

s = load_solution(__file__)


def test_strict_boundary_and_original_order():
    rng = random.Random(13537)
    for n in range(30):
        a = [rng.randrange(-3, 4) for _ in range(n)]
        queries = []
        for _ in range(50):
            l = rng.randrange(n + 1)
            queries.append((l, rng.randrange(l, n + 1), rng.randrange(-4, 5)))
        assert s.count_greater(a, queries) == [
            sum(x > k for x in a[l:r]) for l, r, k in queries
        ]
