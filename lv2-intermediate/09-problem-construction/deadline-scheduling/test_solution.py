"""각 작업 배치를 확인하고 작은 입력의 가능한 모든 작업 순서와 비교한다."""
import itertools
import random
import subprocess
import sys
from pathlib import Path

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def exhaustive_reward(jobs):
    # 가능한 일정을 앞쪽부터 빈날 없이 붙여 보아도 마감일을 넘기지 않는다.
    best = 0
    for size in range(1, len(jobs) + 1):
        for order in itertools.permutations(range(len(jobs)), size):
            if all(day <= jobs[index][0] for day, index in enumerate(order, 1)):
                best = max(best, sum(jobs[index][1] for index in order))
    return best


def check_schedule(jobs, expected):
    assert solution.max_reward(jobs) == expected
    total, selected = solution.schedule_jobs(jobs)
    assert total == expected
    assert all(1 <= day <= jobs[index][0] for day, index in selected)
    assert [day for day, _ in selected] == sorted({day for day, _ in selected})
    assert len({index for _, index in selected}) == len(selected)
    assert sum(jobs[index][1] for _, index in selected) == total


@pytest.mark.parametrize(("jobs", "expected"), [
    ([], 0),
    ([(0, 7), (2, 0), (1, -4)], 0),
    ([(1, 6), (2, 10)], 16),
    ([(1, 6), (2, 10), (2, 9), (4, 5)], 24),
    ([(1, 3), (1, 5), (1, 4)], 5),
    ([(1, 7), (2, 10), (2, 13), (3, 6), (3, 1)], 29),
    ([(2, 4), (2, 4), (2, 4)], 8),
    ([(10**12, 8), (10**12, 5)], 13),
    ([(1, 6), (1, 7), (3, 2), (3, 1), (2, 4), (2, 5), (6, 1)], 15),
])
def test_boundaries(jobs, expected):
    check_schedule(jobs, expected)


def test_random_small_schedules_against_permutations():
    rng = random.Random(13904)
    for _ in range(180):
        jobs = [(rng.randrange(8), rng.randrange(-1, 13)) for _ in range(rng.randrange(7))]
        check_schedule(jobs, exhaustive_reward(jobs))


def test_boj_13904_official_example():
    data = "7\n4 60\n4 40\n1 20\n2 50\n3 30\n4 10\n6 5\n"
    process = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("solution.py"))],
        input=data, text=True, capture_output=True, check=True,
    )
    assert process.stdout == "185\n"
