import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[2, 0, 1, 3]]
    expected = [[3, 1], 2]
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    start = tuple(range(5))
    dist = {start: 0}
    queue = [start]
    for a in queue:
        for i in range(5):
            for j in range(i):
                b = list(a)
                b[i], b[j] = b[j], b[i]
                if tuple(b) not in dist:
                    dist[tuple(b)] = dist[a]+1
                    queue.append(tuple(b))
    for a in dist:
        sizes, count = s.solve(a)
        assert sum(sizes) == 5 and count == dist[a]
