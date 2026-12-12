import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[[1, 1, 4], [3, 0, 3], [4, 1, 0]]]
    expected = [0, 1, 2]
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
    for _ in range(80):
        x = sorted(rng.choices(range(20), k=rng.randint(1, 20)))
        offsets = rng.choices(range(30), k=rng.randint(1, 18))
        a = [[(v - i) ** 2 + c for i, c in enumerate(offsets)] for v in x]
        assert s.solve(a) == [row.index(min(row)) for row in a]
