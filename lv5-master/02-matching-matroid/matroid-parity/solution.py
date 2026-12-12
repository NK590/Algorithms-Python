"""선형 매트로이드 패리티. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

import random


def rank(a, p):
    r = 0
    for j in range(len(a)):
        i = next((i for i in range(r, len(a)) if a[i][j] % p), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        inv = pow(a[r][j], -1, p)
        for i in range(r + 1, len(a)):
            c = a[i][j] * inv % p
            a[i] = [(x - c * y) % p for x, y in zip(a[i], a[r])]
        r += 1
    return r


def solve(pairs, p, trials=4, seed=None):
    if not pairs:
        return 0
    rng = random.Random(seed)
    d = len(pairs[0][0])
    best = 0
    for _ in range(trials):
        a = [[0] * d for _ in range(d)]
        for u, v in pairs:
            t = rng.randrange(p)
            for i in range(d):
                for j in range(i):
                    a[i][j] = (a[i][j] + t * (u[i] * v[j] - u[j] * v[i])) % p
                    a[j][i] = -a[i][j]
        best = max(best, rank(a, p) // 2)
    return best


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
