"""구간을 매번 훑는 점화식과 작은 원문 경로·선택 조합의 전수 탐색으로 대조한다."""

from itertools import product
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def slow_jump_score(scores, distance):
    ending = []
    for i, value in enumerate(scores):
        best = value
        for j in range(max(0, i - distance), i):
            best = max(best, value + ending[j])
        ending.append(best)
    return max(ending)


def best_unrestricted_order(scores, distance):
    def visit(i, used):
        extensions = [0]
        for j in range(len(scores)):
            if abs(j - i) <= distance and j not in used:
                extensions.append(visit(j, used | {j}))
        return scores[i] + max(extensions)

    return max(visit(i, {i}) for i in range(len(scores)))


def mowing_by_enumeration(efficiencies, max_run):
    best = 0
    for chosen in product((False, True), repeat=len(efficiencies)):
        run = 0
        for selected in chosen:
            run = run + 1 if selected else 0
            if run > max_run:
                break
        else:
            best = max(best, sum(e for e, use in zip(efficiencies, chosen) if use))
    return best


def test_jumps_against_quadratic_recurrence():
    rng = random.Random(15678)
    for _ in range(350):
        n = rng.randint(2, 40)
        distance = rng.randint(1, n - 1)
        scores = [rng.randint(-10, 10) for _ in range(n)]
        assert solution.max_jump_score(scores, distance) == slow_jump_score(scores, distance)


def test_jumps_match_paths_that_can_also_go_left():
    for scores in product((-2, 1), repeat=5):
        for distance in range(1, len(scores)):
            assert solution.max_jump_score(scores, distance) == best_unrestricted_order(scores, distance)


@pytest.mark.parametrize("scores,distance,answer", [
    ([5, -100, 6, -100, 8], 2, 19),    # 정확히 D칸 떨어진 후보
    ([6, -9, -8, 7], 2, 7),           # 만료된 양수는 이어 붙일 수 없다
    ([5, 0, -9, 6], 2, 11),           # 동점인 최신 후보가 한 칸 더 오래 생존
    ([-4, -2, -7], 2, -2), ([0], 1, 0),
    ([10**9] * 100_000, 99_999, 10**14),
])
def test_jump_boundaries(scores, distance, answer):
    assert solution.max_jump_score(scores, distance) == answer


def test_mowing_against_all_subsets():
    rng = random.Random(5977)
    for n in range(9):
        efficiencies = [rng.randint(0, 9) for _ in range(n)]
        for k in range(n + 1):
            assert solution.max_mowing_efficiency(efficiencies, k) == mowing_by_enumeration(efficiencies, k)
    assert solution.max_mowing_efficiency([1, 2, 3, 4, 5], 2) == 12


def test_empty_and_invalid_limits():
    assert solution.max_mowing_efficiency([], 0) == 0
    with pytest.raises(ValueError):
        solution.max_jump_score([], 1)
    with pytest.raises(ValueError):
        solution.max_jump_score([3, 4], 0)
    with pytest.raises(ValueError):
        solution.max_mowing_efficiency([1, 2], -1)


@pytest.mark.parametrize("data,expected", [
    ("10 2\n2 7 -5 -4 10 -5 -5 -5 30 -10\n", "40\n"),
    ("3 2\n-4 -2 -7\n", "-2\n"),
])
def test_official_cli_samples(monkeypatch, capsys, data, expected):
    monkeypatch.setattr("sys.stdin", io.StringIO(data))
    solution.main()
    assert capsys.readouterr().out == expected
