import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[[2, 1, 4]], 5]
    expected = [5, [2, 0]]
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
        p = rng.choice([2, 3, 5])
        rows = [rng.choices(range(p), k=4) for _ in range(2)]
        ans = [
            list(t)
            for t in product(range(p), repeat=3)
            if all(sum(x * y for x, y in zip(t, row)) % p == row[-1] for row in rows)
        ]
        count, x = s.solve(rows, p)
        assert count == len(ans) and (x in ans if count else x is None)
