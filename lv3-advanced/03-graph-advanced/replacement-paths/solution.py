"""간선 차단과 대체 경로. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from heapq import heappop, heappush
from math import inf


def solve(n, edges):
    adj = [[] for _ in range(n)]
    for i, (u, v, w) in enumerate(edges):
        if w < 0:
            raise ValueError("도로 길이는 음수가 될 수 없습니다")
        adj[u].append((v, w, i))
        adj[v].append((u, w, i))

    def route(skip):
        d, prev = [0] + [inf] * (n - 1), [None] * n
        heap = [(0, 0)]
        while heap:
            cost, u = heappop(heap)
            if cost != d[u]:
                continue
            for v, w, i in adj[u]:
                if i != skip and d[v] > cost + w:
                    d[v], prev[v] = cost + w, (u, i)
                    heappush(heap, (cost + w, v))
        return d[-1], prev

    base, parent = route(None)
    if base == inf:
        return -1
    v, worst = n - 1, 0
    while v:
        v, edge = parent[v]
        new, _ = route(edge)
        if new == inf:
            return -1
        worst = max(worst, new - base)
    return worst


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
