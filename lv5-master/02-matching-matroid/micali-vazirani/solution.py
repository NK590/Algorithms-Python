"""Micali–Vazirani의 최단 증가 경로 단계. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def phase(graph, mate):
    """극대인 최단 증가 경로 집합을 구한다. 작은 그래프용 명세 구현."""
    n = len(mate)
    layer = [[(v,)] if m < 0 else [] for v, m in enumerate(mate)]
    for depth in range(n // 2):
        taken, paths = set(), []
        for u, neighbors in enumerate(graph):
            for v in neighbors:
                if v <= u or (mate[u] == v) != bool(depth % 2):
                    continue
                for left in layer[u]:
                    if not taken.isdisjoint(left):
                        continue
                    for right in layer[v]:
                        if taken.isdisjoint(right) and set(left).isdisjoint(right):
                            path = left + right[::-1]
                            paths.append(path)
                            taken.update(path)
                            break
        if paths:
            return paths
        nxt = [[] for _ in graph]
        for u, paths in enumerate(layer):
            for path in paths:
                for v in graph[u]:
                    if (mate[u] == v) == bool(depth % 2) and v not in path:
                        nxt[v].append(path + (v,))
        layer = nxt
    return []


def solve(n, edges):
    graph = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            graph[u].add(v)
            graph[v].add(u)
    graph = [sorted(neighbors) for neighbors in graph]
    mate = [-1] * n
    while paths := phase(graph, mate):
        for path in paths:
            for u, v in zip(path[::2], path[1::2]):
                mate[u], mate[v] = v, u
    return sum(m >= 0 for m in mate) // 2


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
