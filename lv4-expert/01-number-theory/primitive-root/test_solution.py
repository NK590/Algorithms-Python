import random
import pytest

from tools.loader import load_solution

s = load_solution(__file__)


def test_enumerate_residues():
    rng = random.Random(3)
    for p in [2, 3, 5, 7, 11, 17, 31, 97]:
        generators = [g for g in range(1, p)
                      if len({pow(g, i, p) for i in range(p - 1)}) == p - 1]
        assert s.primitive_root(p) == min(generators)
        for n in rng.choices([d for d in range(1, p) if (p - 1) % d == 0], k=10):
            w = s.root_of_unity(p, n)
            assert next(i for i in range(1, p) if pow(w, i, p) == 1) == n
    assert s.primitive_root(998244353) == 3
    with pytest.raises(ValueError):
        s.primitive_root(9)
    with pytest.raises(ValueError):
        s.root_of_unity(7, 4)
