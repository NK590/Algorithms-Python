import random
from itertools import product

from tools.loader import load_solution

s = load_solution(__file__)


def test_all_short_rotations():
    assert s.minimum_rotation("") == 0
    rng = random.Random(3789)
    for n in range(1, 9):
        for letters in product("abc", repeat=n):
            word = "".join(letters)
            answer = min((word[i:] + word[:i], i) for i in range(n))
            assert (s.canonical(word), s.minimum_rotation(word)) == answer
            pos = rng.randrange(n)
            assert s.canonical(word[pos:] + word[:pos]) == answer[0]
    assert s.minimum_rotation("ba" * 50000) == 1
