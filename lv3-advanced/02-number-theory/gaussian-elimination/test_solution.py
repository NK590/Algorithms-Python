import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[[1, 1, 3], [1, -1, 1]]]
    expected = ["2", "1"]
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
    from fractions import Fraction

    for _ in range(80):
        a, b, c, d, e, f = rng.choices(range(-6, 7), k=6)
        det = a * e - b * d
        if det:
            assert s.solve([[a, b, c], [d, e, f]]) == [
                str(Fraction(c * e - b * f, det)),
                str(Fraction(a * f - c * d, det)),
            ]
    assert s.solve([[1, 2, 3], [1, 2, 3]]) == "many"
    assert s.solve([[0, 1]]) == "none"
