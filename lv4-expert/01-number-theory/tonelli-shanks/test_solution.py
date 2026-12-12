import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [10, 13]
    expected = 6
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    for p in (2,3,5,7,11,13,17,41,97,257):
        for a in range(p):
            assert s.solve(a,p) == next((x for x in range(p) if x*x%p == a),None)
