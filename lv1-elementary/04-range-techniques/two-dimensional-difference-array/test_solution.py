import io
from itertools import combinations_with_replacement, product
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def paint_each_cell(width, height, updates):
    board = [[0] * width for _ in range(height)]
    for x1, y1, x2, y2, value in updates:
        for y in range(y1, y2):
            for x in range(x1, x2):
                board[y][x] += value
    return board


def test_every_small_rectangle_including_empty_and_outer_boundaries():
    for height, width in product(range(1, 4), range(1, 5)):
        for x1, x2 in combinations_with_replacement(range(width + 1), 2):
            for y1, y2 in combinations_with_replacement(range(height + 1), 2):
                changes = [(x1, y1, x2, y2, 4)]
                assert solution.apply_rectangle_adds(width, height, changes) == paint_each_cell(
                    width, height, changes
                )


def test_many_overlapping_signed_updates_against_direct_painting():
    rng = random.Random(17037)
    for _ in range(240):
        width, height = rng.randint(1, 8), rng.randint(1, 8)
        changes = []
        for _ in range(rng.randrange(18)):
            x1, x2 = sorted((rng.randrange(width + 1), rng.randrange(width + 1)))
            y1, y2 = sorted((rng.randrange(height + 1), rng.randrange(height + 1)))
            changes.append((x1, y1, x2, y2, rng.randint(-3, 5)))
        assert solution.apply_rectangle_adds(width, height, iter(changes)) == paint_each_cell(
            width, height, changes
        )


@pytest.mark.parametrize("update", [(-1, 0, 1, 1, 3), (0, 2, 1, 1, 3), (1, 0, 4, 2, 3)])
def test_out_of_bounds_and_reversed_intervals(update):
    with pytest.raises(ValueError):
        solution.apply_rectangle_adds(3, 2, [update])


def test_cli_official_example(monkeypatch, capsys):
    data = "3 2\n1 1 5 5\n4 4 7 6\n3 3 8 7\n"
    monkeypatch.setattr("sys.stdin", io.StringIO(data))
    solution.main()
    assert capsys.readouterr().out == "8\n"


def test_cli_edge_at_1000_and_three_coats_are_not_two(monkeypatch, capsys):
    data = "3 2\n998 999 1000 1000\n998 999 1000 1000\n999 999 1000 1000\n"
    monkeypatch.setattr("sys.stdin", io.StringIO(data))
    solution.main()
    assert capsys.readouterr().out == "1\n"
