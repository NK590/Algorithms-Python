"""다중 시작점 BFS와 화재 대피. 직접 실행하면 백준 4179 형식으로 최소 탈출 시간을 출력한다."""
from collections import deque
from collections.abc import Iterable
import sys

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def arrival_times(maze: list[str], sources: Iterable[tuple[int, int]]) -> list[list[int]]:
    """각 통행 가능한 칸까지 가장 가까운 출발점의 거리. 벽과 도달 불가 칸은 -1이다."""
    rows, cols = len(maze), len(maze[0])
    times = [[-1] * cols for _ in maze]
    queue = deque()
    for r, c in sources:
        if not (0 <= r < rows and 0 <= c < cols) or maze[r][c] == "#":
            raise ValueError("출발점은 격자 안의 통행 가능한 칸이어야 합니다")
        if times[r][c] == -1:
            times[r][c] = 0
            queue.append((r, c))
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] != "#" and times[nr][nc] == -1:
                times[nr][nc] = times[r][c] + 1
                queue.append((nr, nc))
    return times


def escape_time(maze: list[str]) -> int | None:
    """J에서 시작해 불을 피해 격자 밖에 처음 나가는 시간. 탈출할 수 없으면 None."""
    if not maze or not maze[0] or any(len(row) != len(maze[0]) for row in maze):
        raise ValueError("미로는 비어 있지 않은 직사각형이어야 합니다")
    rows, cols = len(maze), len(maze[0])
    starts = [(r, c) for r, row in enumerate(maze) for c, ch in enumerate(row) if ch == "J"]
    if len(starts) != 1:
        raise ValueError("출발점 J는 한 곳이어야 합니다")
    fire = ((r, c) for r, row in enumerate(maze) for c, ch in enumerate(row) if ch == "F")
    deadline = arrival_times(maze, fire)
    start_r, start_c = starts[0]
    visited = [bytearray(cols) for _ in maze]
    visited[start_r][start_c] = 1
    queue = deque(starts)
    minute = 0
    while queue:
        minute += 1
        for _ in range(len(queue)):
            r, c = queue.popleft()
            if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                return minute
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc  # 현재 칸은 경계가 아니므로 이웃은 모두 격자 안이다.
                if visited[nr][nc] or maze[nr][nc] == "#":
                    continue
                if deadline[nr][nc] != -1 and deadline[nr][nc] <= minute:
                    continue
                visited[nr][nc] = 1
                queue.append((nr, nc))
    return None


def main() -> None:
    read = sys.stdin.readline
    rows, _ = map(int, read().split())
    maze = [read().strip() for _ in range(rows)]
    answer = escape_time(maze)
    print("IMPOSSIBLE" if answer is None else answer)


if __name__ == "__main__":
    main()
