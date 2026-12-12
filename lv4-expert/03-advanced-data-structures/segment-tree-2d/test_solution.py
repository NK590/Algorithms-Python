import random
import pytest

from tools.loader import load_solution

s = load_solution(__file__)


def test_against_grid():
    rng = random.Random(11658)
    for h, w in [(1, 1), (1, 7), (3, 5), (8, 4)]:
        a = [[rng.randint(-10, 10) for _ in range(w)] for _ in range(h)]
        tree = s.SegmentTree2D(a)
        for _ in range(300):
            r, c = rng.randrange(h), rng.randrange(w)
            a[r][c] = rng.randint(-10, 10)
            tree.assign(r, c, a[r][c])
            x, y = sorted(rng.choices(range(h + 1), k=2))
            u, v = sorted(rng.choices(range(w + 1), k=2))
            assert tree.query(x, u, y, v) == sum(sum(row[u:v]) for row in a[x:y])
    with pytest.raises(IndexError):
        tree.assign(-1, 0, 0)
