"""가상 트리와 거리 합. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

import itertools


def solve(parent, queries):
    n = len(parent)
    kids = [[] for _ in parent]
    for i in range(1, n):
        kids[parent[i]].append(i)
    depth, size, tin = [0] * n, [1] * n, [0] * n
    stack, order = [0], []
    while stack:
        u = stack.pop()
        tin[u] = len(order)
        order.append(u)
        for v in kids[u]:
            depth[v] = depth[u] + 1
            stack.append(v)
    for v in reversed(order[1:]):
        size[parent[v]] += size[v]
    up = [[0] + parent[1:]]
    for _ in range(n.bit_length()):
        row = up[-1]
        up.append([row[x] for x in row])

    def above(u, v):
        return tin[u] <= tin[v] < tin[u] + size[u]

    def lca(u, v):
        if above(u, v):
            return u
        for row in reversed(up):
            if not above(row[u], v):
                u = row[u]
        return parent[u]

    def total(query):
        chosen = set(query)
        q = sorted(chosen, key=tin.__getitem__)
        nodes = chosen | {lca(u, v) for u, v in itertools.pairwise(q)}
        stack, edges = [], []
        count = {v: int(v in chosen) for v in nodes}
        for v in sorted(nodes, key=tin.__getitem__):
            while stack and not above(stack[-1], v):
                stack.pop()
            if stack:
                edges.append((stack[-1], v))
            stack.append(v)
        ans = 0
        for u, v in reversed(edges):
            c = count[v]
            ans += c * (len(q) - c) * (depth[v] - depth[u])
            count[u] += c
        return ans

    return list(map(total, queries))


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
