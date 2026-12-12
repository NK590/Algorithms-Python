"""세그먼트 트리 비츠. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from math import inf


def solve(a, ops):
    n = len(a)
    if not n:
        raise ValueError("빈 배열")
    tree = [None] * (4 * n)

    def pull(i):
        x, y = tree[2 * i], tree[2 * i + 1]
        m = max(x[0], y[0])
        second = max(t[1] if t[0] == m else t[0] for t in (x, y))
        tree[i] = [m, second, sum(t[2] for t in (x, y) if t[0] == m), x[3] + y[3]]

    def build(i, l, r):
        if r - l == 1:
            tree[i] = [a[l], -inf, 1, a[l]]
            return
        mid = (l + r) // 2
        build(2 * i, l, mid)
        build(2 * i + 1, mid, r)
        pull(i)

    def cap(i, x):
        t = tree[i]
        if x < t[0]:
            t[3] -= (t[0] - x) * t[2]
            t[0] = x

    def visit(i, l, r, op, b, e, x=0):
        m, second, _, total = tree[i]
        if e <= l or r <= b or (op == "cap" and m <= x):
            return -inf if op == "max" else 0
        if b <= l and r <= e:
            if op != "cap":
                return total if op == "sum" else m
            if second < x:
                cap(i, x)
                return 0
        mid = (l + r) // 2
        cap(2 * i, m)
        cap(2 * i + 1, m)
        left = visit(2 * i, l, mid, op, b, e, x)
        right = visit(2 * i + 1, mid, r, op, b, e, x)
        pull(i)
        return max(left, right) if op == "max" else left + right

    build(1, 0, n)
    out = []
    for op in ops:
        v = visit(1, 0, n, *op)
        if op[0] != "cap":
            out.append(v)
    return out


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
