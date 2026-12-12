import json
import random
import subprocess
import sys
from pathlib import Path

from tools.loader import load_solution

s = load_solution(__file__)


def test_example_and_cli():
    args = [
        5,
        [
            ["link", 0, 1],
            ["link", 1, 2],
            ["link", 3, 4],
            ["link", 3, 1],
            ["diameter", 0],
            ["cut", 3, 1],
            ["diameter", 4],
        ],
    ]
    expected = [3, 1]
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
    n = 12
    adj = [set() for _ in range(n)]
    ops, expected = [], []

    def distances(u):
        d = {u: 0}
        q = [u]
        for v in q:
            for w in adj[v] - d.keys():
                q.append(w)
                d[w] = d[v] + 1
        return d

    for _ in range(500):
        u, v = rng.sample(range(n), 2)
        if v not in distances(u):
            ops.append(["link", u, v])
            adj[u].add(v)
            adj[v].add(u)
        elif v in adj[u]:
            ops.append(["cut", u, v])
            adj[u].remove(v)
            adj[v].remove(u)
        ops.append(["diameter", u])
        expected.append(max(max(distances(w).values()) for w in distances(u)))
    assert s.solve(n, ops) == expected
