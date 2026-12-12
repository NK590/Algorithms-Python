import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [4, [[0, 1, 1], [0, 2, 1], [1, 3, 1], [2, 3, 1]]]
    expected = [[0, 1], [1, 1], [1, 1], [2, 2]]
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
    for _ in range(60):
        e = [(*rng.sample(range(6), 2), rng.randint(1, 3)) for _ in range(12)]
        paths = [[] for _ in range(6)]

        def walk(u, seen, d, paths=paths, e=e):
            paths[u].append(d)
            for a, b, w in e:
                if a == u and b not in seen:
                    walk(b, seen | {b}, d + w)

        walk(0, {0}, 0)
        assert s.solve(6, e) == [[min(p), p.count(min(p))] if p else [-1, 0] for p in paths]
