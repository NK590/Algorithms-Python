"""전체 격자를 직접 채우는 완전 탐색과 좁은 경계만 저장하는 DP를 비교한다."""
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def brute_tilings(height, width):
    filled = set()

    def search():
        for row in range(height):
            for col in range(width):
                if (row, col) in filled:
                    continue
                count = 0
                filled.add((row, col))
                for r, c in ((row, col + 1), (row + 1, col)):
                    if r < height and c < width and (r, c) not in filled:
                        filled.add((r, c))
                        count += search()
                        filled.remove((r, c))
                filled.remove((row, col))
                return count
        return 1

    return search()


def test_rectangles_match_full_grid_enumeration():
    rng = random.Random(1648)
    grids = [(h, w) for h in range(4) for w in range(4)]
    grids.extend((rng.randint(1, 5), rng.randint(1, 6)) for _ in range(30))
    for height, width in grids:
        expected = brute_tilings(height, width)
        modulus = rng.randint(1, 100)
        assert solution.count_tilings(height, width, modulus) == expected % modulus
        assert solution.count_tilings(width, height, modulus) == expected % modulus


def test_known_rectangles_and_modular_count():
    assert solution.count_tilings(3, 6) == 41
    assert solution.count_tilings(1, 5) == 0
    assert solution.count_tilings(1, 12) == 1
    assert solution.count_tilings(2, 20) == 10946 % 9901
    assert solution.count_tilings(0, 0, 1) == 0
    assert solution.count_tilings(2, 2, 1) == 0


@pytest.mark.parametrize("height,width,modulus", [(-1, 2, 7), (1, -1, 7), (1, 1, 0)])
def test_invalid_arguments(height, width, modulus):
    with pytest.raises(ValueError):
        solution.count_tilings(height, width, modulus)


def test_main(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("3 6\n"))
    solution.main()
    assert capsys.readouterr().out == "41\n"
