"""최단 경로 개수와 DAG 전파. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from heapq import heappop, heappush
from math import inf


def solve(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        if w <= 0:
            raise ValueError("양수 간선만 지원합니다")
        adj[u].append((v, w))
    d, count = [0] + [inf] * (n - 1), [1] + [0] * (n - 1)
    heap = [(0, 0)]
    while heap:
        cost, u = heappop(heap)
        if cost != d[u]:
            continue
        for v, w in adj[u]:
            if cost + w < d[v]:
                d[v], count[v] = cost + w, count[u]
                heappush(heap, (d[v], v))
            elif cost + w == d[v]:
                count[v] += count[u]
    return [[-1 if x == inf else x, c] for x, c in zip(d, count)]


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
