"""정점 이중 연결 요소를 간선 번호 목록으로 반환한다. 평행 간선 허용, 자기 루프 제외."""
import sys


def blocks(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        if u == v or not (0 <= u < n and 0 <= v < n):
            raise ValueError("서로 다른 두 정점이 필요합니다")
        adj[u].append((v, i))
        adj[v].append((u, i))

    tin = [-1] * n
    low = [0] * n
    clock = 0
    waiting = []
    result = []
    for root in range(n):
        if tin[root] >= 0:
            continue
        tin[root] = low[root] = clock
        clock += 1
        stack = [(root, -1, iter(adj[root]))]
        while stack:
            u, incoming, neighbors = stack[-1]
            for v, eid in neighbors:
                if eid == incoming:
                    continue
                if tin[v] == -1:
                    waiting.append(eid)
                    tin[v] = low[v] = clock
                    clock += 1
                    stack.append((v, eid, iter(adj[v])))
                    break
                if tin[v] < tin[u]:  # 역방향으로 다시 만났을 때는 넣지 않는다.
                    waiting.append(eid)
                    low[u] = min(low[u], tin[v])
            else:  # u에서 내려간 모든 자식을 처리했다.
                stack.pop()
                if stack:
                    parent = stack[-1][0]
                    low[parent] = min(low[parent], low[u])
                    if low[u] >= tin[parent]:
                        component = []
                        while True:
                            component.append(waiting.pop())
                            if component[-1] == incoming:
                                break
                        result.append(component)
    return result


def main():
    read = sys.stdin.readline
    n, m = map(int, read().split())
    parts = blocks(n, [tuple(map(int, read().split())) for _ in range(m)])
    print(len(parts))
    for part in parts:
        print(*part)


if __name__ == "__main__":
    main()
