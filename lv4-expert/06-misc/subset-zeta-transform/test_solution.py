"""직접 포함 관계 검사, 모든 순서쌍, 실제 이항계수로 변환과 CLI를 검산한다."""
import io
import math
import random
import sys

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def direct_sums(values, supersets):
    result = []
    for mask in range(len(values)):
        if supersets:
            result.append(sum(x for other, x in enumerate(values) if other & mask == mask))
        else:
            result.append(sum(x for other, x in enumerate(values) if other & mask == other))
    return result


@pytest.mark.parametrize("supersets", [False, True])
def test_forward_and_inverse_match_inclusion_and_exclusion(supersets):
    rng = random.Random(162)
    for bits in range(7):
        for _ in range(6):
            original = [rng.randint(-30, 30) for _ in range(1 << bits)]
            table = original.copy()
            solution.zeta_transform(table, supersets=supersets)
            assert table == direct_sums(original, supersets)
            solution.zeta_transform(table, supersets=supersets, inverse=True)
            assert table == original
            # 임의의 누적 표에도 (-1)^비트수차 공식을 독립적으로 적용한다.
            inverse_expected = []
            for mask in range(len(table)):
                total = 0
                for other, value in enumerate(original):
                    included = (mask & other) == (mask if supersets else other)
                    if included:
                        total += (-1) ** ((mask ^ other).bit_count()) * value
                inverse_expected.append(total)
            solution.zeta_transform(table, supersets=supersets, inverse=True)
            assert table == inverse_expected


@pytest.mark.parametrize("operation", ["or", "and"])
def test_convolution_exhausts_all_ordered_pairs(operation):
    rng = random.Random(25563)
    for bits in range(6):
        for _ in range(8):
            a = [rng.randint(-5, 5) for _ in range(1 << bits)]
            b = [rng.randint(-5, 5) for _ in range(1 << bits)]
            original = a.copy(), b.copy()
            expected = [0] * len(a)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    key = (i | j) if operation == "or" else (i & j)
                    expected[key] += x * y
            assert solution.bitwise_convolution(a, b, operation) == expected
            assert (a, b) == original


def test_odd_pair_count_matches_exact_integer_binomial():
    rng = random.Random(18719)
    for _ in range(200):
        values = [rng.randrange(33) for _ in range(rng.randrange(15))]
        expected = sum(math.comb(n, k) % 2 for n in values for k in values if k <= n)
        assert solution.count_odd_binomial_pairs(values) == expected
    assert solution.count_odd_binomial_pairs([0, 0, 0]) == 9


def test_invalid_table_and_operation():
    for bad in ([], [0, 0, 0]):
        with pytest.raises(ValueError):
            solution.zeta_transform(bad)
    with pytest.raises(ValueError):
        solution.bitwise_convolution([1], [2, 3], "or")
    with pytest.raises(ValueError):
        solution.bitwise_convolution([1], [2], "xor")


def test_18719_official_cli(monkeypatch, capsys):
    stream = io.TextIOWrapper(io.BytesIO(b"2\n3\n1 5 6\n3\n1 1 1\n"))
    monkeypatch.setattr(sys, "stdin", stream)
    solution.main()
    assert capsys.readouterr().out.splitlines() == ["4", "9"]
