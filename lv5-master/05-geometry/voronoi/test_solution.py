import itertools
import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[[1, 1], [3, 1]], 4, 2]
    expected = [4.0, 4.0]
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
    from math import isclose

    for k in range(1, 12):
        xs = sorted(rng.sample(range(30), k))
        bounds = [0] + [(x + y) / 2 for x, y in itertools.pairwise(xs)] + [30]
        areas = s.solve([[x, 2] for x in xs], 30, 5)
        assert all(isclose(z, 5 * (b - a)) for z, a, b in zip(areas, bounds, bounds[1:]))
        p = list({(rng.randrange(20), rng.randrange(20)) for _ in range(k)})
        assert isclose(sum(s.solve(p, 20, 20)), 400)
