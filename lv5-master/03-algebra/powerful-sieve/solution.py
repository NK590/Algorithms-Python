"""파워풀 수 체. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from math import isqrt


def solve(n):
    limit = isqrt(n)
    mark = bytearray(limit + 1)
    primes = []
    for i in range(2, limit + 1):
        if not mark[i]:
            primes.append(i)
            for j in range(i * i, limit + 1, i):
                mark[j] = 1

    def visit(start, d, h):
        q = n // d
        total = h * (q * (q + 1) // 2)
        for i in range(start, len(primes)):
            p = primes[i]
            x = d * p * p
            if x > n:
                break
            while x <= n:
                total += visit(i + 1, x, h * (p - p * p))
                x *= p
        return total

    return visit(0, 1, 1)


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
