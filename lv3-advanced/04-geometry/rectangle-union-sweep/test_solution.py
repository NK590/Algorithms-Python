"""정수 단위 칸의 합집합과 비교하고 겹침, 동시 사건, 원문 입력 순서를 확인한다."""
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def count_unit_cells(rectangles):
    occupied = set()
    for x1, y1, x2, y2 in rectangles:
        for x in range(x1, x2):
            for y in range(y1, y2):
                occupied.add((x, y))
    return len(occupied)


def test_shared_side_and_duplicate_leave_one_at_a_time():
    left = (0, 0, 4, 2)
    middle = (2, 1, 6, 3)
    right = (4, 0, 5, 1)
    assert solution.rectangle_union_area([left, middle, left, right]) == 15


def test_nested_cover_reveals_children_after_outer_ends():
    assert solution.rectangle_union_area([(0, -5, 3, 5), (1, -2, 6, 2)]) == 42


def test_offset_wide_gaps_and_degenerate_rectangles():
    size = 10**12
    assert solution.rectangle_union_area([(-size, -size, 0, 0)]) == size**2
    assert solution.rectangle_union_area([(0, 1, 0, 5), (1, 4, 2, 4)]) == 0
    assert solution.rectangle_union_area([]) == 0
    with pytest.raises(ValueError):
        solution.rectangle_union_area([(0, 5, 2, 3)])


def test_matches_unit_cell_union():
    rng = random.Random(7626)
    for _ in range(350):
        rects = []
        for _ in range(rng.randrange(15)):
            x1, x2 = sorted((rng.randint(-5, 5), rng.randint(-5, 5)))
            y1, y2 = sorted((rng.randint(-5, 5), rng.randint(-5, 5)))
            rects.append((x1, y1, x2, y2))
        assert solution.rectangle_union_area(rects) == count_unit_cells(rects)


def test_main_boj_coordinate_order(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("2\n0 3 1 2\n1 2 0 3\n"))
    solution.main()
    assert capsys.readouterr().out == "5\n"
