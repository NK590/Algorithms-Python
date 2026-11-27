"""작은 수열의 모든 부분집합을 열거해 기저, 최댓값, 복원 인덱스를 검산한다."""
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def test_empty_and_input_indices_after_dependent_values():
    b = solution.XorBasis()
    assert b.max_subset_xor() == 0
    assert b.represent(0) == []
    assert b.represent(1) is None
    assert [b.add(x) for x in (6, 5, 3, 0, 1)] == [True, True, False, False, True]
    assert b.rank == 3
    assert b.represent(2) == [0, 1, 4]
    assert b.max_subset_xor() == 7


def test_large_bits_duplicates_and_negative_input():
    b = solution.XorBasis()
    with pytest.raises(ValueError):
        b.add(-5)
    b.add(1 << 130)
    assert not b.add(1 << 130)
    b.add(3)
    assert b.represent((1 << 130) ^ 3) == [0, 2]
    assert b.max_subset_xor() == (1 << 130) + 3


def test_random_subsets_independence_and_witnesses():
    rng = random.Random(13709)
    for _ in range(160):
        b = solution.XorBasis()
        xs = [rng.randrange(64) for _ in range(rng.randrange(10))]
        possible = {0}
        for x in xs:
            assert b.add(x) == (x not in possible)
            possible |= {value ^ x for value in possible}
            assert 1 << b.rank == len(possible)
            assert b.max_subset_xor() == max(possible)
        for target in range(64):
            indices = b.represent(target)
            assert (indices is not None) == (target in possible)
            if indices is not None:
                assert indices == sorted(set(indices))
                value = 0
                for i in indices:
                    value ^= xs[i]
                assert value == target


def test_main(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("3\n1 2 4\n"))
    solution.main()
    assert capsys.readouterr().out == "7\n"
