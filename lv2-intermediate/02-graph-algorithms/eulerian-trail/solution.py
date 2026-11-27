"""방향·무방향 다중 그래프의 오일러 경로. 직접 실행 형식은 백준 3485."""
import sys


def euler_trail(n: int, edges: list[tuple[int, int]], *, directed: bool = False) -> list[int] | None:
    """정점은 0 이상 n 미만이다. 모든 간선을 한 번씩 쓰는 정점열 또는 None을 반환한다."""
    if not edges:
        return [0] if n else []

    adjacency = [[] for _ in range(n)]
    degree = [0] * n  # 무방향은 차수, 방향은 진출 차수 - 진입 차수
    for edge_id, (u, v) in enumerate(edges):
        adjacency[u].append((v, edge_id))
        degree[u] += 1
        if directed:
            degree[v] -= 1
        else:
            adjacency[v].append((u, edge_id))
            degree[v] += 1

    start = edges[0][0]
    if directed:
        if any(abs(d) > 1 for d in degree):
            return None
        sources = [v for v, d in enumerate(degree) if d == 1]
        # 차이들의 합은 0이므로 +1인 정점 수와 -1인 정점 수는 같다.
        if len(sources) > 1:
            return None
        if sources:
            start = sources[0]
    else:
        odd = [v for v, d in enumerate(degree) if d % 2]
        if len(odd) not in (0, 2):
            return None
        if odd:
            start = odd[0]

    used = bytearray(len(edges))
    stack = [start]
    reversed_trail = []
    while stack:
        vertex = stack[-1]
        if not adjacency[vertex]:
            reversed_trail.append(stack.pop())
            continue
        neighbor, edge_id = adjacency[vertex].pop()
        if not used[edge_id]:
            used[edge_id] = 1
            stack.append(neighbor)

    # 차수 조건을 만족해도 다른 연결 요소에 간선이 남을 수 있다.
    if len(reversed_trail) != len(edges) + 1:
        return None
    reversed_trail.reverse()
    return reversed_trail


def main() -> None:
    read = sys.stdin.readline
    for _ in range(int(read())):
        edges = []
        for _ in range(int(read())):
            word = read().strip()
            edges.append((ord(word[0]) - ord("a"), ord(word[-1]) - ord("a")))
        if euler_trail(26, edges, directed=True) is None:
            print("The door cannot be opened.")
        else:
            print("Ordering is possible.")


if __name__ == "__main__":
    main()
