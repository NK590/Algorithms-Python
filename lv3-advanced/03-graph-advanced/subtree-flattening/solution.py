"""반복 DFS와 차분 펜윅 트리로 서브트리에 더하고 정점 값을 조회한다. CLI는 백준 14268 형식이다."""
import sys


def subtree_intervals(children: list[list[int]], root: int = 0) -> tuple[list[int], list[int]]:
    """부모→자식 인접 리스트에서 각 정점의 반열린 DFS 구간 [tin, tout)을 반환한다."""
    n = len(children)
    if not 0 <= root < n:
        raise ValueError("트리 안의 루트가 필요합니다.")
    tin = [-1] * n
    tout = [0] * n
    timer = 0
    stack = [(root, False)]
    while stack:
        vertex, exiting = stack.pop()
        if exiting:
            tout[vertex] = timer
            continue
        if not 0 <= vertex < n or tin[vertex] != -1:
            raise ValueError("각 정점은 트리에서 정확히 한 번 방문해야 합니다.")
        tin[vertex] = timer
        timer += 1
        stack.append((vertex, True))
        for child in reversed(children[vertex]):
            stack.append((child, False))
    if timer != n:
        raise ValueError("루트에서 모든 정점에 도달해야 합니다.")
    return tin, tout


class SubtreeAddPointQuery:
    """초깃값은 모두 0. 정점 번호는 0부터이며 갱신에는 지정한 정점 자신도 포함한다."""

    def __init__(self, children: list[list[int]], root: int = 0):
        self.tin, self.tout = subtree_intervals(children, root)
        self.tree = [0] * (len(children) + 1)

    def _add_boundary(self, position: int, delta: int) -> None:
        i = position + 1  # 펜윅 내부는 1 기반. position == n이면 갱신할 칸이 없다.
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i

    def add_subtree(self, vertex: int, delta: int) -> None:
        self._add_boundary(self.tin[vertex], delta)
        self._add_boundary(self.tout[vertex], -delta)

    def value(self, vertex: int) -> int:
        i = self.tin[vertex] + 1
        total = 0
        while i:
            total += self.tree[i]
            i -= i & -i
        return total


def main() -> None:
    read = sys.stdin.readline
    n, q = map(int, read().split())
    children = [[] for _ in range(n)]
    for employee, manager in enumerate(map(int, read().split())):
        if manager != -1:
            children[manager - 1].append(employee)
    values = SubtreeAddPointQuery(children)
    for _ in range(q):
        command = list(map(int, read().split()))
        employee = command[1] - 1
        if command[0] == 1:
            values.add_subtree(employee, command[2])
        else:
            print(values.value(employee))


if __name__ == "__main__":
    main()
