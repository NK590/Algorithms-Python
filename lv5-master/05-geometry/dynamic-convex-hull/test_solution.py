import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[['add', 0, 0], ['add', 2, 1], ['max', 1, 1], ['del', 2, 1], ['max', 1, 1]]]
    expected = [3, 0]
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    ops,active,want = [],[],[]
    for _ in range(300):
        if active and rng.random()<.4:
            ops.append(["del",*active.pop(rng.randrange(len(active)))])
        else:
            active.append(rng.choices(range(-6,7),k=2))
            ops.append(["add",*active[-1]])
        a,b = rng.choices(range(-8,9),k=2)
        ops.append(["max",a,b])
        want.append(max(a*x+b*y for x,y in active))
    assert s.solve(ops) == want
