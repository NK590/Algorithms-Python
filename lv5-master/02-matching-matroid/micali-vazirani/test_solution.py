import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [4, [[0, 1], [0, 2], [1, 2], [1, 3]]]
    expected = 2
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    def brute(vertices):
        if not vertices:
            return 0
        v = min(vertices)
        rest = vertices - {v}
        return max([brute(rest)] + [1 + brute(rest - {u}) for u in rest if (v, u) in edges])

    for n in range(1, 10):
        for _ in range(25):
            edges = {(i, j) for i in range(n) for j in range(i + 1, n) if rng.randrange(3) == 0}
            assert s.solve(n, edges) == brute(set(range(n)))
