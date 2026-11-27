"""크누스 최적화로 연속한 파일들의 최소 병합 비용을 계산한다. CLI는 백준 11066 형식이다."""
from itertools import accumulate
import sys


def merge_tables(sizes: list[int]) -> tuple[list[list[int]], list[list[int]]]:
    """닫힌 구간별 최소 비용과 가장 오른쪽 최적 분할점을 반환한다."""
    if any(size < 0 for size in sizes):
        raise ValueError("구간 비용이 포함 관계에 따라 증가하려면 파일 크기가 음이 아니어야 합니다.")
    n = len(sizes)
    prefix = list(accumulate(sizes, initial=0))
    cost = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]
    for i in range(n):
        split[i][i] = i

    for length in range(2, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            low = split[left][right - 1]
            high = min(split[left + 1][right], right - 1)
            best = low
            best_cost = cost[left][low] + cost[low + 1][right]
            for k in range(low + 1, high + 1):
                candidate = cost[left][k] + cost[k + 1][right]
                if candidate <= best_cost:  # 동률이면 가장 오른쪽 k를 기록한다.
                    best, best_cost = k, candidate
            split[left][right] = best
            cost[left][right] = best_cost + prefix[right + 1] - prefix[left]
    return cost, split


def min_merge_cost(sizes: list[int]) -> int:
    if not sizes:
        return 0
    cost, _ = merge_tables(sizes)
    return cost[0][-1]


def main() -> None:
    values = iter(map(int, sys.stdin.read().split()))
    for _ in range(next(values)):
        n = next(values)
        print(min_merge_cost([next(values) for _ in range(n)]))


if __name__ == "__main__":
    main()
