"""다항식 합성과 블록 분할. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from math import isqrt


def solve(f, g, n, p):
    if n <= 0 or len(f) > n:
        raise ValueError("길이 확인")
    b = isqrt(n)

    def mul(u, v):
        c = [0] * n
        for i, x in enumerate(u):
            if x:
                for j, y in enumerate(v[: n - i]):
                    c[i + j] = (c[i + j] + x * y) % p
        return c

    powers = [[1] + [0] * (n - 1)]
    for _ in range(b):
        powers.append(mul(powers[-1], g))
    out = [0] * n
    for start in reversed(range(0, len(f), b)):
        out = mul(out, powers[b])
        for coef, base in zip(f[start : start + b], powers):
            out = [(x + coef * y) % p for x, y in zip(out, base)]
    return out


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
