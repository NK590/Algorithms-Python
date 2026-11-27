import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def test_against_enumerating_integers():
    rng = random.Random(17436)
    for _ in range(400):
        limit = rng.randrange(90)
        divisors = [rng.randint(1, 25) for _ in range(rng.randrange(9))]
        expected = sum(any(x % d == 0 for d in divisors) for x in range(1, limit + 1))
        assert solution.count_multiples(limit, divisors) == expected


def test_intersections_and_empty_ranges():
    assert solution.count_multiples(30, [2, 3, 5]) == 22
    assert solution.count_multiples(24, [4, 6, 4]) == 8
    assert solution.count_multiples(0, [1]) == 0
    assert solution.count_multiples(10, []) == 0
    assert solution.count_multiples(10, [12, 18]) == 0
    assert solution.count_multiples(10**12, [1, 2]) == 10**12


def test_an_empty_intersection_only_prunes_its_own_branch():
    # 6과 8의 공배수는 20보다 크지만 6과 9의 교집합에는 18이 있다.
    assert solution.count_multiples(20, [6, 8, 9]) == 6


@pytest.mark.parametrize("limit, divisors", [(-1, []), (10, [0]), (10, [1, -2])])
def test_invalid_values(limit, divisors):
    with pytest.raises(ValueError):
        solution.count_multiples(limit, divisors)


def test_main(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("3 30\n2 3 5\n"))
    solution.main()
    assert capsys.readouterr().out == "22\n"
