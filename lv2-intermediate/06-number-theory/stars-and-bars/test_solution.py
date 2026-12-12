import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [3, 2]
    expected = [8, 4]
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    from itertools import product
    for n in range(6):
        for k in range(1, 5):
            ways = list(product(range(k), repeat=n))
            assert s.solve(n, k) == [len(ways), len({tuple(sorted(w)) for w in ways})]
