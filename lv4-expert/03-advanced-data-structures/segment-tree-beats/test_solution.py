import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[5, 1, 5], [["cap", 0, 3, 3], ["sum", 0, 3], ["cap", 0, 3, 1], ["max", 0, 3]]]
    expected = [7, 1]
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
    for n in range(1, 20):
        a = rng.choices(range(-5, 10), k=n)
        b, ops, out = a.copy(), [], []
        for _ in range(100):
            l, r = sorted(rng.sample(range(n + 1), 2))
            x = rng.randint(-7, 10)
            ops.extend([["cap", l, r, x], ["max", l, r], ["sum", l, r]])
            b[l:r] = [min(v, x) for v in b[l:r]]
            out.extend([max(b[l:r]), sum(b[l:r])])
        assert s.solve(a, ops) == out
