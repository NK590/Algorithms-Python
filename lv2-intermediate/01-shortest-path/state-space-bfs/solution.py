"""상태 공간 BFS: 벽 파괴 횟수 또는 열쇠 집합까지 상태에 포함한다. CLI는 백준 2206."""
from collections import deque
import sys


def _padded_board(grid: list[str]) -> tuple[str, int]:
    if not grid or not grid[0] or any(len(row) != len(grid[0]) for row in grid):
        raise ValueError("격자는 비어 있지 않은 직사각형이어야 합니다")
    stride = len(grid[0]) + 2
    border = "#" * stride
    board = border + "".join("#" + row + "#" for row in grid) + border
    return board, stride


def shortest_with_breaks(grid: list[str], max_breaks: int = 1) -> int:
    """0/1 격자에서 지나야 할 최소 칸 수(양 끝 포함), 불가능하면 -1. 양 끝은 빈칸이다."""
    if max_breaks < 0:
        raise ValueError("벽 파괴 한도는 0 이상이어야 합니다")
    board, stride = _padded_board(grid)
    start = stride + 1
    goal = len(board) - stride - 2
    if board[start] != "0" or board[goal] != "0":
        raise ValueError("출발점과 도착점은 빈칸이어야 합니다")
    shortest_possible = len(grid) + len(grid[0]) - 1
    if max_breaks >= shortest_possible - 2:
        # 오른쪽·아래로만 가는 경로의 두 끝을 제외하면 모두 벽이어도 통과한다.
        return shortest_possible

    # 같은 칸에 이미 같거나 더 짧은 거리로, 더 적은 벽을 써서 왔다면 생략한다.
    best_used = [max_breaks + 1] * len(board)
    best_used[start] = 0
    states_per_cell = max_breaks + 1
    queue = deque([start * states_per_cell])
    offsets = (-stride, stride, -1, 1)
    distance = 1
    while queue:
        for _ in range(len(queue)):
            pos, used = divmod(queue.popleft(), states_per_cell)
            if pos == goal:
                return distance
            for offset in offsets:
                neighbor = pos + offset
                cell = board[neighbor]
                if cell == "#":
                    continue
                next_used = used + (cell == "1")
                if next_used < best_used[neighbor]:
                    best_used[neighbor] = next_used
                    queue.append(neighbor * states_per_cell + next_used)
        distance += 1
    return -1


def shortest_with_keys(grid: list[str]) -> int:
    """백준 1194 형식의 미로에서 아무 출구까지의 최소 이동 횟수. 불가능하면 -1."""
    board, stride = _padded_board(grid)
    start = board.index("0")
    masks = 1 << 6
    seen = bytearray(len(board) * masks)
    seen[start * masks] = 1
    queue = deque([start * masks])
    offsets = (-stride, stride, -1, 1)
    moves = 0
    while queue:
        for _ in range(len(queue)):
            pos, keys = divmod(queue.popleft(), masks)
            if board[pos] == "1":
                return moves
            for offset in offsets:
                neighbor = pos + offset
                cell = board[neighbor]
                if cell == "#":
                    continue
                if "A" <= cell <= "F" and not keys & (1 << (ord(cell) - ord("A"))):
                    continue
                next_keys = keys
                if "a" <= cell <= "f":
                    next_keys |= 1 << (ord(cell) - ord("a"))
                state = neighbor * masks + next_keys
                if not seen[state]:
                    seen[state] = 1
                    queue.append(state)
        moves += 1
    return -1


def main() -> None:
    read = sys.stdin.readline
    height, _ = map(int, read().split())
    print(shortest_with_breaks([read().strip() for _ in range(height)]))


if __name__ == "__main__":
    main()
