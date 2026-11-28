"""직사각형 일괄 덧셈. 직접 실행하면 백준 17037의 정확히 K겹 칠한 면적을 출력한다."""

from collections.abc import Iterable
import sys


def apply_rectangle_adds(
    width: int, height: int, updates: Iterable[tuple[int, int, int, int, int]]
) -> list[list[int]]:
    """영 격자의 [x1,x2) × [y1,y2)에 value를 더한다. 결과의 인덱스는 [y][x]다."""
    if width < 1 or height < 1:
        raise ValueError("격자의 너비와 높이는 양수여야 합니다")
    grid = [[0] * (width + 1) for _ in range(height + 1)]
    for x1, y1, x2, y2, value in updates:
        if not (0 <= x1 <= x2 <= width and 0 <= y1 <= y2 <= height):
            raise ValueError("직사각형의 양 끝은 격자 경계 안에서 순서대로 주어져야 합니다")
        grid[y1][x1] += value
        grid[y1][x2] -= value
        grid[y2][x1] -= value
        grid[y2][x2] += value

    grid.pop()  # y == height인 소거 표식은 실제 칸에 영향을 주지 않는다.
    for row in grid:
        row.pop()
        for x in range(1, width):
            row[x] += row[x - 1]
    for y in range(1, height):
        row, above = grid[y], grid[y - 1]
        for x in range(width):
            row[x] += above[x]
    return grid


def main() -> None:
    read = sys.stdin.readline
    n, coats = map(int, read().split())
    rectangles = (map(int, read().split()) for _ in range(n))
    updates = ((x1, y1, x2, y2, 1) for x1, y1, x2, y2 in rectangles)
    grid = apply_rectangle_adds(1000, 1000, updates)
    print(sum(row.count(coats) for row in grid))


if __name__ == "__main__":
    main()
