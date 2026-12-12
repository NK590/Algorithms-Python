import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [1, 2, 0, 6, 10]
    expected = 4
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
    for _ in range(100):
        m = rng.randint(1, 20)
        x, a, b = rng.choices(range(m), k=3)
        t = rng.randrange(300)
        y = x
        for _ in range(t):
            y = (a * y + b) % m
        assert s.solve(x, a, b, m, t) == y
