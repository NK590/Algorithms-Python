import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [2, 6, 13]
    expected = 5
    assert s.solve(*args) == expected
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("solution.py"))],
                            input=json.dumps(args), capture_output=True, text=True,
                            timeout=10, check=True)
    assert json.loads(result.stdout) == expected


def test_small_cases():
    rng = random.Random(42)
    for p in (2,3,5,7,13,17,41,97):
        g = next(g for g in range(1,p) if len({pow(g,i,p) for i in range(p-1)}) == p-1)
        for i in range(p-1):
            assert s.solve(g,pow(g,i,p),p) == i
