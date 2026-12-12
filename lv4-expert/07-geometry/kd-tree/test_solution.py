import random

from tools.loader import load_solution

s = load_solution(__file__)


def test_distances_ties_and_exclusion():
    rng = random.Random(7890)
    for n in range(40):
        points = [(rng.randrange(5), rng.randrange(5)) for _ in range(n)]
        tree = s.KDTree(points)
        for skip, p in [(None, (0, 0)), *enumerate(points)]:
            expected = min((((x - p[0])**2 + (y - p[1])**2, i)
                            for i, (x, y) in enumerate(points) if i != skip), default=None)
            assert tree.nearest(p, skip) == expected
