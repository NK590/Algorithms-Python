"""가우스 소거와 랭크. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from fractions import Fraction


def solve(rows):
    a = [list(map(Fraction, row)) for row in rows]
    n, r = len(a[0]) - 1, 0
    for j in range(n):
        i = next((k for k in range(r, len(a)) if a[k][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        a[r] = [x / a[r][j] for x in a[r]]
        for k, row in enumerate(a):
            if k != r:
                a[k] = [x - row[j] * y for x, y in zip(row, a[r])]
        r += 1
    if any(row[-1] for row in a[r:]):
        return "none"
    return [str(row[-1]) for row in a[:r]] if r == n else "many"


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
