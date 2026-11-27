"""평면 최근접 점 쌍. 백준 2261 형식으로 점들을 읽어 최소 거리의 제곱을 출력한다."""
from heapq import merge
from itertools import combinations
from operator import itemgetter
import sys


def squared_distance(a: tuple[int, int], b: tuple[int, int]) -> int:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def closest_pair_squared(points: list[tuple[int, int]]) -> int:
    """서로 다른 두 입력 점 사이의 최소 제곱 거리. 좌표 중복을 허용한다."""
    if len(points) < 2:
        raise ValueError("점이 두 개 이상 필요합니다")
    by_x = sorted(points)
    if any(by_x[i] == by_x[i - 1] for i in range(1, len(by_x))):
        return 0

    def solve(lo: int, hi: int) -> tuple[int, list[tuple[int, int]]]:
        if hi - lo <= 3:
            small = by_x[lo:hi]
            best = min(squared_distance(a, b) for a, b in combinations(small, 2))
            return best, sorted(small, key=itemgetter(1))

        mid = (lo + hi) // 2
        split_x = by_x[mid][0]
        left_best, left_y = solve(lo, mid)
        right_best, right_y = solve(mid, hi)
        best = min(left_best, right_best)
        by_y = list(merge(left_y, right_y, key=itemgetter(1)))
        strip = [p for p in by_y if (p[0] - split_x) ** 2 < best]
        for i, point in enumerate(strip):
            j = i + 1
            while j < len(strip) and (strip[j][1] - point[1]) ** 2 < best:
                best = min(best, squared_distance(point, strip[j]))
                j += 1
        return best, by_y

    best, _ = solve(0, len(by_x))
    return best


def main() -> None:
    read = sys.stdin.readline
    n = int(read())
    points = [tuple(map(int, read().split())) for _ in range(n)]
    print(closest_pair_squared(points))


if __name__ == "__main__":
    main()
