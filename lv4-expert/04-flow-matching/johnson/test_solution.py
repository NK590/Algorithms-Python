import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [3, [[0, 1, -2], [1, 2, 3]]]
    expected = [[0, -2, 1], [None, 0, 3], [None, None, 0]]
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
    from math import inf

    for _ in range(80):
        edges = [(*rng.sample(range(5), 2), rng.randint(-2, 6)) for _ in range(9)]
        d = [[0 if i == j else inf for j in range(5)] for i in range(5)]
        for i, j, x in edges:
            d[i][j] = min(x, d[i][j])
        for k in range(5):
            for i in range(5):
                for j in range(5):
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j])
        assert s.solve(5, edges) == (
            None
            if min(d[i][i] for i in range(5)) < 0
            else [[None if x == inf else x for x in row] for row in d]
        )


def test_empty_and_disconnected_negative_cycle():
    assert s.solve(0, []) == []
    assert s.solve(3, [(1, 2, -1), (2, 1, 0)]) is None
    assert s.solve(2, []) == [[0, None], [None, 0]]
