"""인접한 파일을 실제로 합치는 완전 탐색 및 제한 없는 분할점과 비교한다."""
from functools import cache
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


@cache
def brute_merge(files):
    if len(files) <= 1:
        return 0
    candidates = []
    for i in range(len(files) - 1):
        pair = files[i] + files[i + 1]
        after = files[:i] + (pair,) + files[i + 2:]
        candidates.append(pair + brute_merge(after))
    return min(candidates)


def test_costs_and_rightmost_splits_against_all_merges():
    rng = random.Random(11066)
    cases = [[0] * 6, [2] * 5, [3, 0, 0, 3]]
    cases += [[rng.randint(0, 8) for _ in range(rng.randint(1, 7))] for _ in range(50)]
    for sizes in cases:
        costs, splits = solution.merge_tables(sizes)
        for left in range(len(sizes)):
            for right in range(left, len(sizes)):
                files = tuple(sizes[left:right + 1])
                assert costs[left][right] == brute_merge(files)
                if left == right:
                    assert splits[left][right] == left
                    continue
                contenders = [
                    k for k in range(left, right)
                    if brute_merge(tuple(sizes[left:k + 1])) + brute_merge(tuple(sizes[k + 1:right + 1]))
                    + sum(files) == costs[left][right]
                ]
                assert splits[left][right] == max(contenders)
                assert splits[left][right - 1] <= splits[left][right] <= splits[left + 1][right]


def test_empty_single_large_and_negative():
    assert solution.min_merge_cost([]) == solution.min_merge_cost([10]) == 0
    assert solution.min_merge_cost([10**30, 10**30]) == 2 * 10**30
    with pytest.raises(ValueError):
        solution.min_merge_cost([1, -1, 2])


def test_main(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("2\n4\n40 30 30 50\n3\n1 2 3\n"))
    solution.main()
    assert capsys.readouterr().out == "300\n9\n"
