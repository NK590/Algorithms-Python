import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = ['000', '101']
    expected = 1
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    for n in range(1, 7):
        dist = {0: 0}
        queue = [0]
        for x in queue:
            for i in range(n):
                for j in range(i):
                    y = x ^ (1 << i) ^ (1 << j)
                    if y not in dist:
                        dist[y] = dist[x] + 1
                        queue.append(y)
        for x in range(1 << n):
            assert s.solve("0" * n, format(x, f"0{n}b")) == dist.get(x, -1)
