"""최단 경로와 선택 복원. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from collections import deque


def solve(adj, start, end):
    parent = [-1] * len(adj)
    parent[start] = start
    queue = deque([start])
    while queue:
        u = queue.popleft()
        if u == end:
            path = [u]
            while u != start:
                u = parent[u]
                path.append(u)
            return path[::-1]
        for v in adj[u]:
            if parent[v] < 0:
                parent[v] = u
                queue.append(v)
    return []


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
