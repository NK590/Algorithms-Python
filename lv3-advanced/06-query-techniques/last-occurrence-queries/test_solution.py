import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[2, 1, 2], [[0, 3], [2, 3]]]
    expected = [2, 1]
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
    for n in range(30):
        a = rng.choices(range(6), k=n)
        q = [sorted(rng.choices(range(n + 1), k=2)) for _ in range(20)]
        assert s.solve(a, q) == [len(set(a[l:r])) for l, r in q]
