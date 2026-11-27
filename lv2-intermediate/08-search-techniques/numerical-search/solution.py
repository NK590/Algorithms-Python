"""부호로 근을 찾는 이분법과 함수값을 비교하는 실수·정수 최소화."""
import math
import sys
from collections.abc import Callable, Sequence


def _check_interval(lo: float, hi: float, tol: float) -> None:
    if lo > hi or not math.isfinite(hi - lo):
        raise ValueError("유한한 폭의 닫힌 구간이 필요합니다")
    if not math.isfinite(tol) or tol <= 0:
        raise ValueError("허용할 구간 폭은 유한한 양수여야 합니다")


def bisect_root(f: Callable[[float], float], lo: float, hi: float, tol: float = 1e-12) -> float:
    """연속 함수가 끝점에서 0이거나 부호가 다를 때 근 하나의 근삿값을 반환한다."""
    _check_interval(lo, hi, tol)
    left, right = f(lo), f(hi)
    if left == 0:
        return lo
    if right == 0:
        return hi
    if (left > 0) == (right > 0):
        raise ValueError("양 끝점의 함수값 부호가 다르거나 끝점이 근이어야 합니다")

    while hi - lo > tol:
        mid = lo + (hi - lo) / 2
        if mid == lo or mid == hi:
            break
        value = f(mid)
        if value == 0:
            return mid
        if (value > 0) == (left > 0):
            lo = mid
        else:
            hi = mid
    return lo + (hi - lo) / 2


def ternary_argmin(f: Callable[[float], float], lo: float, hi: float, tol: float = 1e-12) -> float:
    """최솟값 구간 밖에서 엄격히 감소한 뒤 증가하는 함수의 최소 위치를 근사한다."""
    _check_interval(lo, hi, tol)
    while hi - lo > tol:
        third = (hi - lo) / 3
        x, y = lo + third, hi - third
        if not lo < x < y < hi:
            break
        fx, fy = f(x), f(y)
        if fx < fy:
            hi = y
        elif fx > fy:
            lo = x
        else:
            lo, hi = x, y
    mid = lo + (hi - lo) / 2
    return min((lo, mid, hi), key=f)


def integer_convex_argmin(cost: Callable[[int], int], lo: int, hi: int) -> int:
    """차분이 단조 증가(같아도 됨)인 정수 비용의 가장 왼쪽 최소 위치."""
    if lo > hi:
        raise ValueError("닫힌 구간에 정수가 하나 이상 필요합니다")
    while lo < hi:
        mid = (lo + hi) // 2
        if cost(mid) <= cost(mid + 1):
            hi = mid
        else:
            lo = mid + 1
    return lo


def sine_equation_root(a: int, b: int, c: int) -> float:
    """백준 14786의 조건 0 < b ≤ a, c > 0에서 a*x + b*sin(x) = c를 푼다."""
    def residual(x: float) -> float:
        return math.fsum((a * x, b * math.sin(x), -c))

    return bisect_root(residual, 0.0, (c + b) / a + 1.0)


def point_segment_distance(a: Sequence[float], b: Sequence[float], p: Sequence[float]) -> float:
    """선분의 위치를 t ∈ [0, 1]로 나타내 점 p와의 최소 거리를 구한다."""
    delta = [end - start for start, end in zip(a, b, strict=True)]
    offset = [start - point for start, point in zip(a, p, strict=True)]

    def squared(t: float) -> float:
        return sum((s + t * d) ** 2 for s, d in zip(offset, delta))

    best = ternary_argmin(squared, 0.0, 1.0)
    return math.sqrt(squared(best))


def minimum_pole_cost(positions: Sequence[int]) -> int:
    """0에서 시작하는 오름차순 전봇대 좌표를 양의 정수 간격으로 맞추는 최소 이동량."""
    def cost(gap: int) -> int:
        return sum(abs(x - i * gap) for i, x in enumerate(positions))

    best_gap = integer_convex_argmin(cost, 1, max(1, positions[-1]))
    return cost(best_gap)


def main() -> None:
    coordinates = list(map(int, sys.stdin.readline().split()))
    a, b, p = coordinates[:3], coordinates[3:6], coordinates[6:]
    print(f"{point_segment_distance(a, b, p):.12f}")


if __name__ == "__main__":
    main()
