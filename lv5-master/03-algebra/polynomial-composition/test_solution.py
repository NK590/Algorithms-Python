import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[1, 2, 1], [0, 1, 1], 4, 101]
    expected = [1, 2, 3, 2]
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
    for n in range(1, 15):
        f, g = [rng.choices(range(13), k=n) for _ in range(2)]
        a = [0] * n
        for x in reversed(f):
            a = [sum(a[j] * g[i - j] for j in range(i + 1)) % 101 for i in range(n)]
            a[0] = (a[0] + x) % 101
        assert s.solve(f, g, n, 101) == a
