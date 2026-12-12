import random
from math import gcd

import pytest

from tools.loader import load_solution

s = load_solution(__file__)


def test_against_first_visit():
    rng = random.Random(4357)
    for m in range(2, 65):
        for a in range(m):
            if a and gcd(a, m) > 1:
                with pytest.raises(ValueError):
                    s.discrete_log(a, 1, m)
                continue
            first = {}
            for x in range(m):
                first.setdefault(pow(a, x, m), x)
            for b in [0, 1, *rng.choices(range(m), k=10)]:
                assert s.discrete_log(a, b, m) == first.get(b)
