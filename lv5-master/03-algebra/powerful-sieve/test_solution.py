import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [5]
    expected = 13
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    def rad(v):
        i, ans = 2,1
        while i<=v:
            if v%i == 0:
                ans *= i
                while v%i == 0:
                    v //= i
            i += 1
        return ans
    total = 0
    for i in range(1,301):
        total += rad(i)
        assert s.solve(i) == total
