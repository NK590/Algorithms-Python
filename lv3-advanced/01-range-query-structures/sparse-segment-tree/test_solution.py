import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [1000000000000, [["add", 7, 3], ["add", 999999999999, 4], ["sum", 0, 8]]]
    expected = [3]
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
    a, ops, out = [0] * 11, [], []
    for _ in range(150):
        i = rng.randrange(11)
        a[i] -= i
        l, r = sorted(rng.choices(range(12), k=2))
        ops += [["add", i, -i], ["sum", l, r]]
        out.append(sum(a[l:r]))
    assert s.solve(11, ops) == out
