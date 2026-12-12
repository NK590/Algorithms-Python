"""소수 법 가우스 소거. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(rows, p):
    a = [[x % p for x in row] for row in rows]
    n = len(a[0]) - 1
    pivots = []
    for j in range(n):
        r = len(pivots)
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        inv = pow(a[r][j], -1, p)
        a[r] = [v * inv % p for v in a[r]]
        for k, row in enumerate(a):
            if k != r:
                a[k] = [(x - row[j] * y) % p for x, y in zip(row, a[r])]
        pivots.append(j)
    if any(row[-1] for row in a[len(pivots) :]):
        return [0, None]
    x = [0] * n
    for col, row in zip(pivots, a):
        x[col] = row[-1]
    return [p ** (n - len(pivots)), x]


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
