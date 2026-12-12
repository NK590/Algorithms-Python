import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [3, [[0, 1, 1], [1, 2, 1], [0, 2, 5]]]
    expected = 3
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

    for _ in range(35):
        edges = [(*rng.sample(range(5), 2), rng.randint(1, 9)) for _ in range(9)]

        def brute(skip, edges=edges):
            d = [0] + [inf] * 4
            for _ in range(4):
                for i, (u, v, w) in enumerate(edges):
                    if i != skip:
                        d[v] = min(d[v], d[u] + w)
                        d[u] = min(d[u], d[v] + w)
            return d[-1]

        high = max(map(brute, range(9)))
        assert s.solve(5, edges) == (-1 if high == inf else high - brute(None))


def test_invalid_length_and_parallel_roads():
    import pytest

    with pytest.raises(ValueError):
        s.solve(2, [(0, 1, -1)])
    assert s.solve(2, [(0, 1, 2), (0, 1, 5)]) == 3
    assert s.solve(2, [(0, 1, 1)]) == -1
