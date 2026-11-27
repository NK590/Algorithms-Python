"""도로를 최대 K개 포장했을 때 0번에서 n-1번까지의 최소 시간. CLI는 백준 1162 형식이다."""
import heapq
from math import inf
import sys


def minimum_travel_time(n: int, roads: list[tuple[int, int, int]], limit: int) -> int | None:
    """무방향 도로 (u, v, 시간)의 가중치는 0 이상이다. 도착할 수 없으면 None."""
    if n < 1 or limit < 0:
        raise ValueError("도시는 한 개 이상이고 포장 한도는 음이 아니어야 합니다.")
    graph = [[] for _ in range(n)]
    for u, v, time in roads:
        if time < 0:
            raise ValueError("다익스트라는 음수 이동 시간을 지원하지 않습니다.")
        graph[u].append((v, time))
        graph[v].append((u, time))

    limit = min(limit, n - 1)  # 최적해 중에는 단순 경로가 있다.
    distance = [[inf] * (limit + 1) for _ in range(n)]
    distance[0][0] = 0
    heap = [(0, 0, 0)]
    while heap:
        elapsed, city, used = heapq.heappop(heap)
        if elapsed != distance[city][used]:
            continue
        if city == n - 1:
            return elapsed
        for neighbor, time in graph[city]:
            normal = elapsed + time
            if normal < distance[neighbor][used]:
                distance[neighbor][used] = normal
                heapq.heappush(heap, (normal, neighbor, used))
            if used < limit and elapsed < distance[neighbor][used + 1]:
                distance[neighbor][used + 1] = elapsed
                heapq.heappush(heap, (elapsed, neighbor, used + 1))
    return None


def main() -> None:
    read = sys.stdin.readline
    n, m, limit = map(int, read().split())
    roads = []
    for _ in range(m):
        a, b, time = map(int, read().split())
        roads.append((a - 1, b - 1, time))
    print(minimum_travel_time(n, roads, limit))  # 백준 1162는 도달 가능성을 보장한다.


if __name__ == "__main__":
    main()
