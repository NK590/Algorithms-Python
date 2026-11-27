"""작은 함수의 직접 추적과 순환 소속·반복 합성을 대조한다."""
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def returns_to_start(successor, start):
    current = successor[start]
    for _ in range(len(successor)):
        if current == start:
            return True
        current = successor[current]
    return False


def test_cycle_members_and_jumps_match_direct_walks():
    rng = random.Random(17435)
    for _ in range(200):
        n = rng.randrange(1, 13)
        successor = [rng.randrange(n) for _ in range(n)]
        assert solution.cycle_members(successor) == [
            returns_to_start(successor, start) for start in range(n)
        ]
        jumps = solution.SuccessorJumps(successor, 40)
        for start in range(n):
            position = start
            for steps in range(41):
                assert jumps.jump(start, steps) == position
                position = successor[position]


def test_independent_cycles_and_merged_tails():
    assert solution.cycle_members([]) == []
    assert solution.cycle_members([1, 2, 1, 2, 4, 3]) == [False, True, True, False, True, False]


def test_zero_limit_and_large_bit_positions():
    jumps = solution.SuccessorJumps([0], 0)
    assert jumps.jump(0, 0) == 0
    for steps in (-1, 1):
        with pytest.raises(ValueError):
            jumps.jump(0, steps)
    with pytest.raises(ValueError):
        solution.SuccessorJumps([0], -1)
    huge = (1 << 90) + 5
    assert solution.SuccessorJumps([1, 2, 0], huge).jump(1, huge) == (1 + huge) % 3


def test_long_tail_without_recursion():
    n = 50_000
    successor = list(range(1, n)) + [n - 1]
    assert solution.cycle_members(successor) == [False] * (n - 1) + [True]
    assert solution.SuccessorJumps(successor, n).jump(0, n) == n - 1


def test_cli_one_based(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("6\n2 3 2 3 5 4\n3\n1 6\n5 6\n8 5\n"))
    solution.main()
    assert capsys.readouterr().out.splitlines() == ["4", "2", "5"]
