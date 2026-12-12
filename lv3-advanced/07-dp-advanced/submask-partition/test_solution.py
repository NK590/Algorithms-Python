import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[0, 2, 3, 4]]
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

    def partitions(bits):
        if not bits:
            yield []
            return
        x = bits[-1]
        for groups in partitions(bits[:-1]):
            yield groups + [x]
            for i, g in enumerate(groups):
                yield groups[:i] + [g + x] + groups[i + 1 :]

    for n in range(7):
        cost = rng.choices(range(-8, 16), k=1 << n)
        assert s.solve(cost) == min(
            sum(cost[g] for g in p) for p in partitions([1 << i for i in range(n)])
        )
