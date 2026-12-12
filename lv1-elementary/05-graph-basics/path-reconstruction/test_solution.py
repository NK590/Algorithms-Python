import itertools
import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[[1, 2], [3], [3], []], 0, 3]
    expected = [0, 1, 3]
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
    for n in range(1, 12):
        g = [[j for j in range(n) if rng.random() < 0.3] for _ in range(n)]
        d = [n] * n
        d[0] = 0
        for _ in g:
            for v, row in enumerate(g):
                for w in row:
                    d[w] = min(d[w], d[v] + 1)
        for v in range(n):
            path = s.solve(g, 0, v)
            assert len(path) == (d[v] + 1 if d[v] < n else 0)
            assert all(y in g[x] for x, y in itertools.pairwise(path))
