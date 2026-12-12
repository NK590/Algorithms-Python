import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[[[1, 0, 0], [0, 1, 0]], [[0, 1, 0], [0, 0, 1]]], 1000000007]
    expected = 1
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
    from itertools import combinations

    for n in range(2, 9):
        basis = [[int(i == j) for j in range(n)] for i in range(n)]
        e = rng.choices(list(combinations(range(n), 2)), k=9)
        best = max(
            k
            for k in range(n // 2 + 1)
            if any(len(set(sum(m, ()))) == 2 * k for m in combinations(e, k))
        )
        assert s.solve([[basis[u], basis[v]] for u, v in e], 1000000007, seed=0) == best
