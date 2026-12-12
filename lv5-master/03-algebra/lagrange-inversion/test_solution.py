import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[1, 0, 1], 5, 101]
    expected = 2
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
    for _ in range(20):
        a, b, c = rng.choices(range(1, 20), k=3)
        y = [0, a]
        for i in range(2, 14):
            y.append((b * y[i - 1] + c * sum(y[j] * y[i - 1 - j] for j in range(i))) % 101)
            assert s.solve([a, b, c], i, 101) == y[i]
