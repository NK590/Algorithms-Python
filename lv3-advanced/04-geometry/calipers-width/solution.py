"""회전하는 캘리퍼스와 최소 폭. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from math import sqrt


def solve(hull):
    n = len(hull)
    if n < 3:
        return 0.0
    j = 1
    best = None
    for i, (x, y) in enumerate(hull):
        u, v = hull[(i + 1) % n]
        dx, dy = u - x, v - y

        def area(k, dx=dx, dy=dy, x=x, y=y):
            a, b = hull[k % n]
            return dx * (b - y) - dy * (a - x)

        while area(j + 1) > area(j):
            j += 1
        num, den = area(j) ** 2, dx * dx + dy * dy
        if best is None or num * best[1] < den * best[0]:
            best = num, den
    return sqrt(best[0] / best[1])


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
