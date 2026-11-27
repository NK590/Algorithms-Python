"""벽 선택의 전수 조사, 문자 집합을 사용하는 미로 기준 풀이와 비교한다."""
from collections import deque
from heapq import heappop, heappush
from itertools import combinations, permutations
from pathlib import Path
import random
import subprocess
import sys

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def neighbors(grid, row, col):
    for dr, dc in DIRECTIONS:
        nr, nc = row + dr, col + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            yield nr, nc


def distance_after_removing(grid, removed):
    queue = deque([(0, 0, 1)])
    seen = {(0, 0)}
    while queue:
        r, c, distance = queue.popleft()
        if (r, c) == (len(grid) - 1, len(grid[0]) - 1):
            return distance
        for nr, nc in neighbors(grid, r, c):
            if (nr, nc) not in seen and (grid[nr][nc] == "0" or (nr, nc) in removed):
                seen.add((nr, nc))
                queue.append((nr, nc, distance + 1))
    return None


def brute_breaks(grid, limit):
    walls = [(r, c) for r, row in enumerate(grid) for c, cell in enumerate(row) if cell == "1"]
    answers = []
    for size in range(min(len(walls), limit) + 1):
        for choice in combinations(walls, size):
            length = distance_after_removing(grid, set(choice))
            if length is not None:
                answers.append(length)
    return min(answers, default=-1)


def key_set_oracle(grid):
    """사전에서 (행, 열, 정렬한 보유 열쇠 문자열)별로 최단 거리를 관리하는 다익스트라."""
    start, = [(r, c, "") for r, row in enumerate(grid) for c, cell in enumerate(row) if cell == "0"]
    queue = [(0, start)]
    distance = {start: 0}
    while queue:
        cost, position = heappop(queue)
        r, c, keys = position
        if grid[r][c] == "1":
            return cost
        for nr, nc in neighbors(grid, r, c):
            cell = grid[nr][nc]
            if cell == "#" or (cell.isupper() and cell.lower() not in keys):
                continue
            inventory = "".join(sorted(set(keys + cell))) if cell.islower() else keys
            state = (nr, nc, inventory)
            if cost + 1 < distance.get(state, float("inf")):
                distance[state] = cost + 1
                heappush(queue, (cost + 1, state))
    return -1


def test_breaks_match_all_wall_choices():
    rng = random.Random(2206)
    for _ in range(150):
        height, width = rng.randint(1, 4), rng.randint(1, 4)
        cells = rng.choices("01", k=height * width)
        cells[0] = cells[-1] = "0"
        grid = ["".join(cells[r:r + width]) for r in range(0, len(cells), width)]
        for limit in range(3):
            assert solution.shortest_with_breaks(grid, limit) == brute_breaks(grid, limit)


def test_coordinate_only_fails_for_every_neighbor_order():
    grid = ["010100", "000110", "111110"]
    assert solution.shortest_with_breaks(grid) == brute_breaks(grid, 1) == 10
    for order in permutations(DIRECTIONS):
        queue = deque([(0, 0, 0)])
        seen = {(0, 0)}
        while queue:
            r, c, used = queue.popleft()
            for dr, dc in order:
                nr, nc = r + dr, c + dc
                if (nr, nc) in seen or not (0 <= nr < 3 and 0 <= nc < 6):
                    continue
                new_used = used + (grid[nr][nc] == "1")
                if new_used <= 1:
                    seen.add((nr, nc))
                    queue.append((nr, nc, new_used))
        assert (2, 5) not in seen


def test_keys_match_independent_character_inventory():
    rng = random.Random(1194)
    for _ in range(250):
        height, width = rng.randint(2, 4), rng.randint(2, 4)
        cells = rng.choices("...##aabAB1", k=height * width)
        start, goal = rng.sample(range(len(cells)), 2)
        cells[start], cells[goal] = "0", "1"
        grid = ["".join(cells[r:r + width]) for r in range(0, len(cells), width)]
        assert solution.shortest_with_keys(grid) == key_set_oracle(grid)


def test_key_identity_door_reuse_and_sixth_bit():
    assert solution.shortest_with_keys(["a0A.A1"]) == 6
    assert solution.shortest_with_keys(["b0A1"]) == -1
    assert solution.shortest_with_keys(["f0.F..1"]) == 7
    assert solution.shortest_with_keys(["0A1", ".#.", ".1."]) == 3


def test_break_limits_degenerate_sizes_and_rectangles():
    assert solution.shortest_with_breaks(["0"], 0) == 1
    assert solution.shortest_with_breaks(["0110"], 1) == -1
    assert solution.shortest_with_breaks(["0110"], 10**20) == 4
    assert solution.shortest_with_breaks(["0"] * 1000, 0) == 1000
    with pytest.raises(ValueError):
        solution.shortest_with_breaks(["0"], -1)


@pytest.mark.parametrize(("source", "answer"), [
    ("6 4\n0100\n1110\n1000\n0000\n0111\n0000\n", "15"),
    ("4 4\n0111\n1111\n1111\n1110\n", "-1"),
])
def test_official_2206_samples(source, answer):
    program = Path(__file__).with_name("solution.py")
    run = subprocess.run([sys.executable, program], input=source, text=True,
                         capture_output=True, check=True)
    assert run.stdout.strip() == answer
