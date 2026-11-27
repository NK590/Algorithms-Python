"""포함배제로 1부터 limit까지 주어진 양의 정수 중 하나의 배수인 수를 센다.

직접 실행하면 백준 17436 형식으로 첫 줄에 약수의 개수와 상한,
둘째 줄에 약수들을 받아 합집합의 크기를 출력한다.
"""
from math import lcm
import sys


def count_multiples(limit: int, divisors: list[int]) -> int:
    """1 이상 limit 이하에서 divisors 중 하나 이상으로 나누어지는 수의 개수."""
    if limit < 0 or any(divisor <= 0 for divisor in divisors):
        raise ValueError("상한은 0 이상, 약수는 양수여야 합니다")
    candidates = sorted({divisor for divisor in divisors if divisor <= limit})
    if candidates and candidates[0] == 1:
        return limit

    def visit(start: int, common: int, sign: int) -> int:
        total = 0
        for index in range(start, len(candidates)):
            multiple = lcm(common, candidates[index])
            if multiple > limit:
                continue
            total += sign * (limit // multiple)
            total += visit(index + 1, multiple, -sign)
        return total

    return visit(0, 1, 1)


def main() -> None:
    _, limit = map(int, sys.stdin.readline().split())
    divisors = list(map(int, sys.stdin.readline().split()))
    print(count_multiples(limit, divisors))


if __name__ == "__main__":
    main()
