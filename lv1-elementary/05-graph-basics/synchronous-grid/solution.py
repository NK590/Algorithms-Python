"""격자의 동시 확산과 경계 순환. 직접 실행하면 백준 17144 형식으로 남은 먼지의 합을 출력한다."""
import sys

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def diffuse(room: list[list[int]]) -> list[list[int]]:
    """먼지를 5로 나눈 몫을 청정기가 없는 이웃마다 보내고 새 격자를 반환한다."""
    rows, cols = len(room), len(room[0])
    result = [row.copy() for row in room]
    for r, row in enumerate(room):
        for c, amount in enumerate(row):
            if amount < 5:
                continue
            share = amount // 5
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and room[nr][nc] != -1:
                    result[nr][nc] += share
                    result[r][c] -= share
    return result


def _air_path(outlet: int, outer_row: int, cols: int, step: int) -> list[tuple[int, int]]:
    """청정기 바로 오른쪽부터 흡입구 직전까지 바람이 지나는 순서."""
    path = [(outlet, c) for c in range(1, cols)]
    path.extend((r, cols - 1) for r in range(outlet + step, outer_row + step, step))
    path.extend((outer_row, c) for c in range(cols - 2, -1, -1))
    path.extend((r, 0) for r in range(outer_row - step, outlet, -step))
    return path


def simulate_dust(room: list[list[int]], seconds: int) -> list[list[int]]:
    """각 초마다 확산 후 청정기를 가동한다. 원본을 보존하며 최종 격자를 반환한다."""
    if seconds < 0 or not room or len(room[0]) < 2:
        raise ValueError("시간은 0 이상이고 방은 두 열 이상이어야 합니다")
    rows, cols = len(room), len(room[0])
    if any(len(row) != cols for row in room):
        raise ValueError("모든 행의 길이가 같아야 합니다")
    filters = [(r, c) for r, row in enumerate(room) for c, value in enumerate(row) if value == -1]
    if len(filters) != 2:
        raise ValueError("청정기는 두 칸이어야 합니다")
    (upper, col1), (lower, col2) = filters
    if col1 != 0 or col2 != 0 or lower != upper + 1 or upper == 0 or lower == rows - 1:
        raise ValueError("청정기는 첫 열의 두 연속 행에 있고 위아래에 순환할 공간이 있어야 합니다")
    paths = (_air_path(upper, 0, cols, -1), _air_path(lower, rows - 1, cols, 1))
    current = [row.copy() for row in room]
    for _ in range(seconds):
        current = diffuse(current)
        for path in paths:
            air = 0
            for r, c in path:
                current[r][c], air = air, current[r][c]
    return current


def main() -> None:
    read = sys.stdin.readline
    rows, _, seconds = map(int, read().split())
    room = [list(map(int, read().split())) for _ in range(rows)]
    final = simulate_dust(room, seconds)
    print(sum(value for row in final for value in row if value > 0))


if __name__ == "__main__":
    main()
