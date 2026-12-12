"""서로소 밑의 이산 로그. 직접 실행은 백준 4357 형식."""
from math import gcd, isqrt
import sys


def discrete_log(a: int, b: int, mod: int) -> int | None:
    """a**x ≡ b인 최소 x >= 0. a=0은 따로 처리하며 0**0=1로 둔다."""
    if mod < 2:
        raise ValueError("법은 2 이상이어야 합니다")
    a, b = a % mod, b % mod
    if a == 0:
        return 0 if b == 1 else (1 if b == 0 else None)
    if gcd(a, mod) != 1:
        raise ValueError("0이 아닌 밑은 법과 서로소여야 합니다")

    step = isqrt(mod - 1) + 1
    baby = {}
    value = 1
    for j in range(step):
        baby.setdefault(value, j)
        value = value * a % mod
    factor = pow(value, -1, mod)  # a^(-step)
    for i in range(step):
        if b in baby:
            return i * step + baby[b]
        b = b * factor % mod
    return None


def main():
    for line in sys.stdin:
        if line.strip():
            p, a, b = map(int, line.split())
            result = discrete_log(a, b, p)
            print("no solution" if result is None else result)


if __name__ == "__main__":
    main()
