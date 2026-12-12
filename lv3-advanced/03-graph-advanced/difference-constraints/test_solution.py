import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [2, [[0, 1, -2], [1, 0, 3]]]
    expected = [0, -2]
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
    from itertools import product

    for _ in range(60):
        e = [(*rng.sample(range(3), 2), rng.randint(-2, 2)) for _ in range(4)]

        def ok(a, e=e):
            return all(a[v] - a[u] <= c for u, v, c in e)

        x = s.solve(3, e)
        assert (x is not None) == any(ok(a) for a in product(range(-4, 1), repeat=3))
        assert x is None or ok(x)
