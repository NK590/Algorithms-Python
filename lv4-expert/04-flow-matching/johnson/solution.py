"""존슨 알고리즘. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from heapq import heappop, heappush
from math import inf


def solve(n, edges):
    if n == 0:
        return []
    h = [0] * n
    for _ in range(n):
        old = h.copy()
        for u, v, w in edges:
            h[v] = min(h[v], h[u] + w)
        if old == h:
            break
    else:
        return None
    adj = [[] for _ in h]
    for u, v, w in edges:
        adj[u].append((v, w + h[u] - h[v]))
    ans = []
    for start in range(n):
        d = [inf] * n
        d[start] = 0
        heap = [(0, start)]
        while heap:
            x, u = heappop(heap)
            if x != d[u]:
                continue
            for v, w in adj[u]:
                if d[v] > x + w:
                    d[v] = x + w
                    heappush(heap, (x + w, v))
        ans.append([None if x == inf else x - h[start] + h[v] for v, x in enumerate(d)])
    return ans


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
