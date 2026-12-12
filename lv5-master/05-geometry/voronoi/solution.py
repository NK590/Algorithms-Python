"""보로노이 다이어그램과 영역 절단. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(points, w, h):
    if len(set(map(tuple, points))) != len(points):
        raise ValueError("중복점")
    out = []
    for x, y in points:
        poly = [(0, 0), (w, 0), (w, h), (0, h)]
        for u, v in points:
            if (x, y) == (u, v):
                continue

            def side(q, u=u, v=v, x=x, y=y):
                return 2 * ((u - x) * q[0] + (v - y) * q[1]) - (u * u + v * v - x * x - y * y)

            keep = []
            for a, b in zip(poly, poly[1:] + poly[:1]):
                da, db = side(a), side(b)
                if da <= 0:
                    keep.append(a)
                if da * db < 0:
                    t = da / (da - db)
                    keep.append(tuple(i + t * (j - i) for i, j in zip(a, b)))
            poly = keep
        area = sum(a * d - b * c for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]))
        out.append(abs(area) / 2)
    return out


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
