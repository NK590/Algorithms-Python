import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[0, 0], [[0, 1, 0, 2, -3], [1, 0, 0, 2, 1]]]
    expected = -4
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
    from itertools import product

    for _ in range(80):
        edges = [
            (*rng.sample(range(3), 2), rng.randrange(2), 2, rng.randrange(-4, 5)) for _ in range(5)
        ]
        b = [1, 0, -1]
        costs = []
        for flows in product(*(range(e[2], 3) for e in edges)):
            net = [0] * 3
            for f, (u, v, *_) in zip(flows, edges):
                net[u] += f
                net[v] -= f
            if net == b:
                costs.append(sum(x * e[-1] for x, e in zip(flows, edges)))
        assert s.solve(b, edges) == min(costs, default=None)
