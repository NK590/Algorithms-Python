import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[[0, 0], [3, 0], [3, 2], [0, 2]]]
    expected = 2.0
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
    from math import hypot, isclose

    hull = load_solution(Path(__file__).resolve().parents[1] / "convex-hull/solution.py")
    for _ in range(80):
        p = hull.convex_hull([(rng.randrange(12), rng.randrange(15)) for _ in range(9)])
        widths = []
        for (x, y), (u, v) in zip(p, p[1:] + p[:1]):
            widths.append(
                max(abs((a - x) * (v - y) - (b - y) * (u - x)) for a, b in p) / hypot(u - x, v - y)
            )
        assert isclose(s.solve(p), min(widths))
