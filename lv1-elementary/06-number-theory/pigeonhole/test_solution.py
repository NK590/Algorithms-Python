import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[2, 4, 5]]
    expected = [0, 2]
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    for n in range(1, 50):
        a = rng.choices(range(-10, 11), k=n)
        i, j = s.solve(a)
        assert 0 <= i < j <= n and sum(a[i:j]) % n == 0
