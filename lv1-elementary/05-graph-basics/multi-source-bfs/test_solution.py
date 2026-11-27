import io
import random

from tools.loader import load_solution

solution = load_solution(__file__)


def escape_by_time_slices(maze):
    """매 분 불붙은 집합과 사람이 있을 수 있는 모든 칸을 동시에 한 단계 갱신한다."""
    rows, cols = len(maze), len(maze[0])
    floor = {(r, c) for r in range(rows) for c in range(cols) if maze[r][c] != "#"}
    fire = {cell for cell in floor if maze[cell[0]][cell[1]] == "F"}
    people = {cell for cell in floor if maze[cell[0]][cell[1]] == "J"}
    neighbors = {p: {q for q in floor if abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1} for p in floor}
    for minute in range(1, len(floor) + 1):
        if any(r in (0, rows - 1) or c in (0, cols - 1) for r, c in people):
            return minute
        fire = fire.union(*(neighbors[p] for p in fire))
        people = {q for p in people for q in neighbors[p]} - fire
    return None


def test_earliest_arrival_and_impenetrable_walls():
    maze = ["...#.", ".#.#.", "...#."]
    sources = [(0, 0), (2, 2), (2, 2)]
    assert solution.arrival_times(maze, sources) == [[0, 1, 2, -1, -1],
                                                     [1, -1, 1, -1, -1],
                                                     [2, 1, 0, -1, -1]]
    assert solution.arrival_times([".."], []) == [[-1, -1]]


def test_boundaries_and_simultaneous_arrival():
    assert solution.escape_time(["J"]) == 1
    assert solution.escape_time(["#.#", "#J#", "#F#"]) == 2
    assert solution.escape_time(["F.#", "#J#", "###"]) is None
    assert solution.escape_time(["###", "#J#", "###"]) is None
    assert solution.escape_time(["#.#", "#J#", "###"]) == 2


def test_random_against_simultaneously_evolving_sets():
    rng = random.Random(4179)
    for _ in range(350):
        rows, cols = rng.randint(2, 6), rng.randint(2, 6)
        cells = [[rng.choice("....##F") for _ in range(cols)] for _ in range(rows)]
        cells[rng.randrange(rows)][rng.randrange(cols)] = "J"
        maze = ["".join(row) for row in cells]
        assert solution.escape_time(maze) == escape_by_time_slices(maze)


def test_main_official_example(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("4 4\n####\n#JF#\n#..#\n#..#\n"))
    solution.main()
    assert capsys.readouterr().out == "3\n"
