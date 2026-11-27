import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def oracle_tick(room, upper):
    """도착 칸이 이웃에게 받은 양을 모으고, 청정기는 각 목적지의 이전 칸을 직접 읽는다."""
    rows, cols = len(room), len(room[0])
    cells = [(r, c) for r in range(rows) for c in range(cols) if room[r][c] >= 0]
    after = [row.copy() for row in room]
    for r, c in cells:
        near = [(x, y) for x, y in cells if abs(x - r) + abs(y - c) == 1]
        after[r][c] = (room[r][c] - len(near) * (room[r][c] // 5)
                       + sum(room[x][y] // 5 for x, y in near))
    result = [row.copy() for row in after]
    lower = upper + 1
    for r, c in cells:
        if r in (upper, lower):
            result[r][c] = 0 if c == 1 else after[r][c - 1]
        elif r in (0, rows - 1) and c < cols - 1:
            result[r][c] = after[r][c + 1]
        elif c == cols - 1:
            result[r][c] = after[r + (1 if r < upper else -1)][c]
        elif c == 0:
            result[r][c] = after[r + (-1 if r < upper else 1)][c]
    return result


def test_tick_against_destination_based_oracle():
    rng = random.Random(17144)
    for _ in range(160):
        rows, cols = rng.randint(4, 8), rng.randint(2, 7)
        upper = rng.randint(1, rows - 3)
        room = [[rng.randint(0, 50) for _ in range(cols)] for _ in range(rows)]
        room[upper][0] = room[upper + 1][0] = -1
        original = [row.copy() for row in room]
        seconds = rng.randrange(5)
        expected = original
        for _ in range(seconds):
            expected = oracle_tick(expected, upper)
        assert solution.simulate_dust(room, seconds) == expected
        assert room == original


def test_newly_arrived_dust_does_not_travel_twice():
    assert solution.diffuse([[25, 0, 0]]) == [[20, 5, 0]]
    assert solution.diffuse([[0, 0, 25]]) == [[0, 5, 20]]
    assert solution.diffuse([[10, -1, 5]]) == [[10, -1, 5]]


def test_dust_at_both_intakes_is_removed():
    room = [[4, 0, 0], [-1, 1, 0], [-1, 3, 0], [2, 0, 0]]
    assert solution.simulate_dust(room, 1) == [[0, 0, 0], [-1, 0, 1], [-1, 0, 3], [0, 0, 0]]


@pytest.mark.parametrize("seconds, expected", [
    (1, 188), (2, 188), (3, 186), (4, 178), (5, 172), (20, 71), (30, 52), (50, 46),
])
def test_main_official_examples(seconds, expected, monkeypatch, capsys):
    data = f"""7 8 {seconds}
0 0 0 0 0 0 0 9
0 0 0 0 3 0 0 8
-1 0 5 0 0 0 22 0
-1 8 0 0 0 0 0 0
0 0 0 0 0 10 43 0
0 0 5 0 15 0 0 0
0 0 40 0 0 0 20 0
"""
    monkeypatch.setattr("sys.stdin", io.StringIO(data))
    solution.main()
    assert capsys.readouterr().out == f"{expected}\n"
