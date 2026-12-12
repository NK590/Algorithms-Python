import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[1, 2], [3, 4]]
    expected = [11, 10]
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
    for k in range(7):
        n = 1 << k
        a, b = [rng.choices(range(-5, 6), k=n) for _ in range(2)]
        assert s.solve(a, b) == [sum(x * b[i ^ v] for i, x in enumerate(a)) for v in range(n)]
