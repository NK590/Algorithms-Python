"""리루팅으로 가중 트리의 모든 정점에서 다른 정점까지의 거리 합을 구한다.

직접 실행하면 백준 7812의 여러 트리를 읽어 각 트리에서 가장 작은 거리 합을 출력한다.
정점 번호는 0부터 시작하며 단독 줄 0은 입력의 끝이다.
"""
import sys


def distance_sums(n: int, edges: list[tuple[int, int, int]]) -> list[int]:
    """0..n-1번 정점 각각에서 모든 정점까지의 거리 합. 간선 길이는 0 이상."""
    if n < 1 or len(edges) != n - 1:
        raise ValueError("트리는 정점이 하나 이상이고 간선이 n-1개여야 합니다")
    neighbors = [[] for _ in range(n)]
    for u, v, length in edges:
        if not (0 <= u < n and 0 <= v < n) or length < 0:
            raise ValueError("정점 번호 또는 간선 길이가 범위를 벗어났습니다")
        neighbors[u].append((v, length))
        neighbors[v].append((u, length))

    parent = [-1] * n
    parent[0] = 0
    edge_to_parent = [0] * n
    order = [0]
    for u in order:
        for v, length in neighbors[u]:
            if parent[v] == -1:
                parent[v] = u
                edge_to_parent[v] = length
                order.append(v)
    if len(order) != n:
        raise ValueError("트리의 모든 정점이 연결되어야 합니다")

    size = [1] * n
    sums = [0] * n
    for v in reversed(order[1:]):
        size[parent[v]] += size[v]
        sums[0] += size[v] * edge_to_parent[v]
    for v in order[1:]:
        sums[v] = sums[parent[v]] + (n - 2 * size[v]) * edge_to_parent[v]
    return sums


def main() -> None:
    for line in sys.stdin:
        n = int(line)
        if n == 0:
            break
        edges = [tuple(map(int, sys.stdin.readline().split())) for _ in range(n - 1)]
        print(min(distance_sums(n, edges)))


if __name__ == "__main__":
    main()
