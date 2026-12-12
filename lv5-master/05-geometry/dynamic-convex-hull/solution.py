"""삽입·삭제가 있는 동적 볼록 껍질. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from collections import Counter
from math import isqrt


def chain(points, sign):
    extreme = {}
    for x, y in points:
        z = sign * y
        extreme[x] = max(extreme.get(x, z), z)
    hull = []
    for x, y in extreme.items():
        while len(hull) >= 2:
            (a, b), (c, d) = hull[-2:]
            if (c - a) * (y - b) < (d - b) * (x - a):
                break
            hull.pop()
        hull.append((x, y))
    return hull


def solve(ops):
    pts = sorted({(x, y) for op, x, y in ops if op != "max"})
    width = isqrt(len(pts)) + 1
    index = {v: i // width for i, v in enumerate(pts)}
    count, hulls, out = Counter(), {}, []
    for op, a, b in ops:
        if op not in {"add", "del", "max"}:
            raise ValueError("알 수 없는 연산")
        if op != "max":
            v = a, b
            count[v] += 1 if op == "add" else -1
            if count[v] < 0:
                raise ValueError("없는 점")
            k = index[v]
            active = [p for p in pts[k * width : (k + 1) * width] if count[p]]
            hulls[k] = (chain(active, 1), chain(active, -1))
            continue
        best = None
        for pair in hulls.values():
            h = pair[b < 0]
            if not h:
                continue

            def dot(i, a=a, b=b, h=h):
                return a * h[i][0] + abs(b) * h[i][1]

            l, r = 0, len(h) - 1
            while l < r:
                m = (l + r) // 2
                if dot(m) < dot(m + 1):
                    l = m + 1
                else:
                    r = m
            best = dot(l) if best is None else max(best, dot(l))
        out.append(best)
    return out


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
