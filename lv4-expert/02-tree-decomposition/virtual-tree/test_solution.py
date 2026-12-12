import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[-1, 0, 0, 1], [[2, 3], [0, 1, 3]]]
    expected = [3, 4]
    assert s.solve(*args) == expected
    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("solution.py"))],
        input=json.dumps(args),
        capture_output=True,
        text=True,
        timeout=10,
        check=True,
    )
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    from itertools import combinations

    for n in range(1, 30):
        p = [-1] + [rng.randrange(i) for i in range(1, n)]
        sets = [set()]
        for v in range(1, n):
            sets.append(sets[p[v]] | {v})
        q = [rng.choices(range(n), k=i) for i in range(10)]
        assert s.solve(p, q) == [
            sum(len(sets[u] ^ sets[v]) for u, v in combinations(set(a), 2)) for a in q
        ]
