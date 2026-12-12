import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[['+', 2], ['+', 5], ['?', 1], ['-', 5], ['?', 1]]]
    expected = [4, 3]
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    a, ops, want = [], [], []
    for _ in range(300):
        op = rng.choice("++-?") if a else "+"
        x = rng.choice([1 << 35, rng.randrange(12)])
        if op == "+":
            a.append(x)
        elif op == "-":
            x = a.pop(rng.randrange(len(a)))
        else:
            want.append(max(v ^ x for v in a))
        ops.append([op, x])
    assert s.solve(ops) == want
