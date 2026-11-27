"""작은 길이의 모든 문자열을 직접 나열해 모든 순위, 바로 바깥 순위까지 비교한다."""
from itertools import product
from math import comb
from pathlib import Path
import subprocess
import sys

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def test_every_az_rank_against_enumeration():
    for n in range(9):
        words = ["".join(chars) for chars in product("az", repeat=n)]
        for a in range(n + 1):
            valid = [word for word in words if word.count("a") == a]
            assert solution.kth_az(a, n - a, 0) is None
            for k, expected in enumerate(valid, 1):
                assert solution.kth_az(a, n - a, k) == expected
            assert solution.kth_az(a, n - a, len(valid) + 1) is None


def test_every_binary_rank_against_enumeration():
    for n in range(8):
        words = ["".join(chars) for chars in product("01", repeat=n)]
        for limit in range(n + 2):
            valid = [word for word in words if word.count("1") <= limit]
            for k, expected in enumerate(valid, 1):
                assert solution.kth_binary_at_most(n, limit, k) == expected
            assert solution.kth_binary_at_most(n, limit, 0) is None
            assert solution.kth_binary_at_most(n, limit, len(valid) + 1) is None


def test_block_boundaries_with_capped_counts():
    assert solution.kth_az(2, 2, 3) == "azza"
    assert solution.kth_az(2, 2, 4) == "zaaz"
    assert solution.kth_binary_at_most(4, 1, 4) == "0100"
    assert solution.kth_binary_at_most(4, 1, 5) == "1000"
    assert solution.kth_binary_at_most(5, 3, 19) == "10011"


def exact_az_rank(word):
    """z를 볼 때마다 a가 먼저인 앞쪽 블록을 정확한 이항 계수로 더한다."""
    a, z = word.count("a"), word.count("z")
    rank = 1
    for char in word:
        if char == "a":
            a -= 1
        else:
            if a:
                rank += comb(a + z - 1, a - 1)
            z -= 1
    return rank


def test_large_instances_and_rank_range():
    total = comb(200, 100)
    for k in [1, 10**9, total // 2, total]:
        word = solution.kth_az(100, 100, k)
        assert len(word) == 200 and word.count("a") == 100
        assert exact_az_rank(word) == k
    assert solution.kth_az(100, 100, total + 1) is None
    assert solution.kth_binary_at_most(31, 31, 2**31) == "1" * 31


def test_degenerate_counts_and_bad_sizes():
    assert solution.kth_az(0, 0, 1) == ""
    assert solution.kth_binary_at_most(0, 3, 1) == ""
    assert solution.kth_az(2, 2, -1) is None
    assert solution.kth_binary_at_most(2, 1, -1) is None
    with pytest.raises(ValueError):
        solution.kth_az(2, -1, 1)
    with pytest.raises(ValueError):
        solution.kth_binary_at_most(2, -1, 1)


@pytest.mark.parametrize(("stdin", "expected"), [
    ("2 2 2", "azaz"),
    ("2 2 6", "zzaa"),
    ("10 10 1000000000", "-1"),
    ("7 4 47", "aaazazaazaz"),
])
def test_1256_official_cli_samples(stdin, expected):
    program = Path(__file__).with_name("solution.py")
    run = subprocess.run([sys.executable, program], input=stdin + "\n", text=True,
                         capture_output=True, check=True)
    assert run.stdout.strip() == expected
