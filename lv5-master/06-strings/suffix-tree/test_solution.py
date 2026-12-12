import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = ["aba"]
    expected = 5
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
    for n in range(35):
        t = "".join(rng.choices("abc", k=n))
        assert s.solve(t) == len({t[i:j] for i in range(n) for j in range(i + 1, n + 1)})
        nodes = s.build(t)
        assert sum(node[3] for node in nodes) == n
