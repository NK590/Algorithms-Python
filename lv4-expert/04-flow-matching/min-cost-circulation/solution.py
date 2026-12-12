"""최소 비용 순환 유량. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from math import inf


def solve(supply, edges):
    n = len(supply)
    if sum(supply):
        return None
    b, arcs, total = supply.copy(), [], 0

    def add(u, v, cap, cost):
        arcs.extend([[u, v, cap, cost], [v, u, 0, -cost]])

    for u, v, l, r, w in edges:
        if not 0 <= l <= r:
            raise ValueError("유량 범위")
        f = r if w < 0 else l
        total += w * f
        b[u] -= f
        b[v] += f
        add(u, v, r - f, w)
        arcs[-1][2] = f - l
    need = 0
    for i, x in enumerate(b):
        if x > 0:
            need += x
            add(n, i, x, 0)
        elif x < 0:
            add(i, n + 1, -x, 0)
    while need:
        d = [inf] * (n + 2)
        d[n] = 0
        prev = [-1] * (n + 2)
        for _ in range(n + 1):
            for i, (u, v, c, w) in enumerate(arcs):
                if c and d[u] + w < d[v]:
                    d[v], prev[v] = d[u] + w, i
        if d[-1] == inf:
            return None
        path = []
        v = n + 1
        while v != n:
            path.append(prev[v])
            v = arcs[prev[v]][0]
        amount = min(arcs[i][2] for i in path)
        for i in path:
            arcs[i][2] -= amount
            arcs[i ^ 1][2] += amount
        need -= amount
        total += amount * d[-1]
    return total


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
