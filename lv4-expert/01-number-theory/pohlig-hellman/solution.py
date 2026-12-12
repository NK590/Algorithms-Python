"""폴리그–헬먼 이산 로그. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(g, h, p):
    if not g % p or not h % p:
        raise ValueError("곱셈군 원소가 필요합니다")
    n = p - 1
    factors = {}
    q = 2
    while q * q <= n:
        while n % q == 0:
            factors[q] = factors.get(q, 0) + 1
            n //= q
        q += 1
    if n > 1:
        factors[n] = 1
    result, mod = 0, 1
    for q, e in factors.items():
        base = pow(g, (p - 1) // q, p)
        if base == 1:
            raise ValueError("원시근이 필요합니다")
        log, v = {}, 1
        for i in range(q):
            log[v] = i
            v = v * base % p
        r, place = 0, 1
        for _ in range(e):
            x = pow(h * pow(g, -r, p), (p - 1) // (place * q), p)
            r += place * log[x]
            place *= q
        result += mod * ((r - result) * pow(mod, -1, place) % place)
        mod *= place
    return result


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
