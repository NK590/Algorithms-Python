import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [[-1, 0, 0], [2, 1, 1]]
    expected = [[1, 2], [1, 1], [1, 1]]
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
    from collections import Counter

    for n in range(1, 26):
        p = [-1] + [rng.randrange(i) for i in range(1, n)]
        a = rng.choices(range(5), k=n)
        groups = [[] for _ in p]
        for v, x in enumerate(a):
            while v >= 0:
                groups[v].append(x)
                v = p[v]
        ans = []
        for g in groups:
            c = Counter(g)
            x = min(c, key=lambda x: (-c[x], x))
            ans.append([x, c[x]])
        assert s.solve(p, a) == ans
