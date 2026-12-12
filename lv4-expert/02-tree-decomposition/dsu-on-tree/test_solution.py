import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[-1, 0, 0, 1], [8, 8, 7, 9]]
    expected = [3, 2, 1, 1]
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
    for n in range(1, 60):
        p = [-1] + [rng.randrange(i) for i in range(1, n)]
        c = rng.choices(range(9), k=n)
        sets = [{x} for x in c]
        for i in reversed(range(1, n)):
            sets[p[i]] |= sets[i]
        assert s.solve(p, c) == list(map(len, sets))
