"""라그랑주 역전과 합성 역함수. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(phi, n, p):
    if not 1 <= n < p or not phi[0] % p:
        raise ValueError("가역 조건 확인")

    def mul(a, b):
        out = [0] * n
        for i, x in enumerate(a):
            for j, y in enumerate(b[: n - i]):
                out[i + j] = (out[i + j] + x * y) % p
        return out

    base, result, k = phi[:n], [1], n
    while k:
        if k & 1:
            result = mul(result, base)
        base = mul(base, base)
        k //= 2
    return result[n - 1] * pow(n, -1, p) % p


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
