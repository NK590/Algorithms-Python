import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[[0, 3], [2, 5]]]
    expected = [0, 4, 1]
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
    for n in range(10):
        a = [sorted(rng.sample(range(12), 2)) for _ in range(n)]
        ans = [0] * (n + 1)
        for x in range(min((l for l, r in a), default=0), max((r for l, r in a), default=0)):
            ans[sum(l <= x < r for l, r in a)] += 1
        assert s.solve(a) == ans
