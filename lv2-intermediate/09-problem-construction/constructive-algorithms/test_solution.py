from itertools import permutations, product
import io

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def pair_count(word):
    return sum(first == "A" and second == "B"
               for i, first in enumerate(word) for second in word[i + 1:])


def test_ab_feasibility_and_witness_against_all_short_words():
    for n in range(10):
        achievable = {pair_count(word) for word in product("AB", repeat=n)}
        for k in range(-1, n * (n - 1) // 2 + 2):
            word = solution.make_ab(n, k)
            if k in achievable:
                assert isinstance(word, str) and len(word) == n and set(word) <= {"A", "B"}
                assert pair_count(word) == k
            else:
                assert word is None


def subsequence_lengths(values):
    rising = [1] * len(values)
    falling = [1] * len(values)
    for i, value in enumerate(values):
        for j in range(i):
            if values[j] < value:
                rising[i] = max(rising[i], rising[j] + 1)
            else:
                falling[i] = max(falling[i], falling[j] + 1)
    return max(rising), max(falling)


def test_permutation_against_exhaustive_feasibility():
    for n in range(1, 8):
        possible = {subsequence_lengths(p) for p in permutations(range(1, n + 1))}
        for increasing, decreasing in product(range(1, n + 1), repeat=2):
            result = solution.make_permutation(n, increasing, decreasing)
            if (increasing, decreasing) in possible:
                assert sorted(result) == list(range(1, n + 1))
                assert subsequence_lengths(result) == (increasing, decreasing)
            else:
                assert result is None


@pytest.mark.parametrize("n,k,possible", [(3, 2, True), (2, 0, True), (5, 8, False), (10, 12, True),
                                          (0, 0, True), (0, 1, False), (50, 625, True)])
def test_ab_cli_checks_properties_not_a_fixed_witness(n, k, possible, monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO(f"{n} {k}\n"))
    solution.main()
    line = capsys.readouterr().out
    if possible:
        word = line.removesuffix("\n")
        assert line.endswith("\n") and len(word) == n and set(word) <= {"A", "B"}
        assert pair_count(word) == k
    else:
        assert line == "-1\n"


def test_invalid_lengths():
    with pytest.raises(ValueError):
        solution.make_ab(-1, 0)
    with pytest.raises(ValueError):
        solution.make_permutation(3, 0, 2)
