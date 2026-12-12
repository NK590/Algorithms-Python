import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [2, [[0, 1, 2], [1, 1, 3]], 2]
    expected = [-1, 5]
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
        edges = [
            (i, j, rng.randrange(5))
            for i in range(6)
            for j in range(i + 1, 6)
            if rng.random() < 0.7
        ]
        paths = [[0]] + [[] for _ in range(5)]
        for u, v, w in edges:
            paths[v].extend(x + w for x in paths[u])
        for k in (1, 2, 3):
            assert s.solve(6, edges, k) == [sorted(p)[k - 1] if len(p) >= k else -1 for p in paths]
    assert s.solve(1, [[0, 0, 0]], 20) == [0]
