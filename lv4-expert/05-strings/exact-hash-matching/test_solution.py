import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = ["aca", "a", 2]
    expected = [0, 2]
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
    for _ in range(120):
        a = "".join(rng.choices("abcd", k=25))
        b = "".join(rng.choices("abcd", k=rng.randrange(6)))
        assert s.solve(a, b, rng.randint(1, 6)) == [
            i for i in range(len(a) + 1) if a[i : i + len(b)] == b
        ]
