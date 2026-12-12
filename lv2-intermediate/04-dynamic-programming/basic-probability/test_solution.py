import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [2, 2, 2]
    expected = ['5/6', '1']
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    from itertools import combinations
    from fractions import Fraction
    for _ in range(80):
        n = rng.randint(1, 10)
        r, k = rng.randrange(n+1), rng.randrange(n+1)
        counts = [sum(i < r for i in c) for c in combinations(range(n), k)]
        assert s.solve(r, n-r, k) == [str(Fraction(x, len(counts))) for x in
                                     (len(counts)-counts.count(0), sum(counts))]
