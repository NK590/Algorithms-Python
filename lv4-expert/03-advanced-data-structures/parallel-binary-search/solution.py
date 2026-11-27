"""병렬 이분 탐색과 Union-Find. 백준 1396의 최소 온도와 연결 요소 크기를 구한다."""
from operator import itemgetter
import sys


def _find(parent: list[int], vertex: int) -> int:
    while parent[vertex] >= 0:
        if parent[parent[vertex]] >= 0:
            parent[vertex] = parent[parent[vertex]]
        vertex = parent[vertex]
    return vertex


def first_connections(
    n: int, edges: list[tuple[int, int, int]], queries: list[tuple[int, int]]
) -> list[tuple[int, int] | None]:
    """정점은 0부터, 간선은 (u, v, 양의 가중치). 단절은 None, 같은 정점은 (0, 1)."""
    sorted_edges = sorted(edges, key=itemgetter(2))
    group_ends = []
    for i, (_, _, weight) in enumerate(sorted_edges, 1):
        if i == len(sorted_edges) or sorted_edges[i][2] != weight:
            group_ends.append(i)

    steps = len(group_ends)
    low = [0] * len(queries)
    high = [steps + 1] * len(queries)
    answers: list[tuple[int, int] | None] = [None] * len(queries)
    for i, (u, v) in enumerate(queries):
        if u == v:
            high[i] = 0
            answers[i] = (0, 1)

    while True:
        buckets = [[] for _ in range(steps + 1)]
        pending = False
        for i in range(len(queries)):
            if high[i] - low[i] > 1:
                mid = (low[i] + high[i]) // 2
                buckets[mid].append(i)
                pending = True
        if not pending:
            return answers

        parent = [-1] * n  # 루트에는 연결 요소 크기의 음수를 저장한다.
        start = 0
        for step, end in enumerate(group_ends, 1):
            weight = sorted_edges[end - 1][2]
            for j in range(start, end):
                u, v, _ = sorted_edges[j]
                a, b = _find(parent, u), _find(parent, v)
                if a != b:
                    if parent[a] > parent[b]:
                        a, b = b, a
                    parent[a] += parent[b]
                    parent[b] = a
            start = end
            # 동률 간선을 모두 반영한 시점의 연결 요소 크기가 필요하다.
            for i in buckets[step]:
                u, v = queries[i]
                root = _find(parent, u)
                if root == _find(parent, v):
                    high[i] = step
                    answers[i] = (weight, -parent[root])
                else:
                    low[i] = step


def main() -> None:
    read = sys.stdin.readline
    n, m = map(int, read().split())
    edges = []
    for _ in range(m):
        u, v, weight = map(int, read().split())
        edges.append((u - 1, v - 1, weight))
    queries = []
    for _ in range(int(read())):
        u, v = map(int, read().split())
        queries.append((u - 1, v - 1))
    for answer in first_connections(n, edges, queries):
        if answer is None:
            print(-1)
        else:
            print(*answer)


if __name__ == "__main__":
    main()
