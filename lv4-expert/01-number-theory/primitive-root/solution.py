"""소수 p에서 최소 양의 원시근과 지정한 위수의 단위근을 찾는다."""
import sys

# bundle: pollard-rho
from pathlib import Path
from runpy import run_path

_nt = run_path(str(Path(__file__).resolve().parents[1] / "pollard-rho/solution.py"))
is_prime, factorize = _nt["is_prime"], _nt["factorize"]
# end bundle


def primitive_root(p: int) -> int:
    if not 2 <= p < 2**62 or not is_prime(p):
        raise ValueError("2 이상 2^62 미만인 소수만 지원합니다")
    if p == 2:
        return 1
    tests = [(p - 1) // q for q in factorize(p - 1)]
    for g in range(2, p):
        if all(pow(g, e, p) != 1 for e in tests):
            return g
    raise AssertionError("소수의 곱셈군은 순환군입니다")


def root_of_unity(p: int, n: int) -> int:
    """위수가 정확히 n인 원소를 반환한다."""
    if n < 1 or (p - 1) % n:
        raise ValueError("n은 p-1의 양의 약수여야 합니다")
    return pow(primitive_root(p), (p - 1) // n, p)


if __name__ == "__main__":
    print(primitive_root(int(input())))
