import random
from itertools import product

from tools.loader import load_solution

s = load_solution(__file__)


def test_all_placements():
    rng = random.Random(2629)
    for _ in range(80):
        a = [rng.randrange(7) for _ in range(rng.randrange(7))]
        differences = {sum(x * y for x, y in zip(a, signs))
                       for signs in product((-1, 0, 1), repeat=len(a))}
        masses = list(range(sum(a) + 2))
        assert s.measurable(a, masses) == [x in differences for x in masses]
        sums = {sum(x * y for x, y in zip(a, mask))
                for mask in product((0, 1), repeat=len(a))}
        assert s.subset_sums(a, 10) == sum(1 << x for x in sums if x <= 10)
    assert s.subset_sums([10**9], 3) == 1
