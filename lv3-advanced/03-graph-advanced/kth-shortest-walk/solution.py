"""K번째 최단 경로. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from heapq import heappop, heappush


def solve(n, edges, k):
    if k < 1 or n < 1:
        raise ValueError("양수 입력 필요")
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        if w < 0:
            raise ValueError("음수 간선")
        adj[u].append((v, w))
    used, ans = [0] * n, [-1] * n
    heap = [(0, 0)]
    while heap:
        d, u = heappop(heap)
        if used[u] == k:
            continue
        used[u] += 1
        if used[u] == k:
            ans[u] = d
        for v, w in adj[u]:
            if used[v] < k:
                heappush(heap, (d + w, v))
    return ans


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
