"""고정 구간의 가치 합을 최대화하고 선택한 입력 인덱스를 복원한다. CLI는 백준 19623."""
from bisect import bisect_right
from collections.abc import Sequence
import sys


def weighted_interval_schedule(intervals: Sequence[tuple[int, int, int]]) -> tuple[int, list[int]]:
    """(시작, 끝, 가치) 반열린 구간 중 최대 가치와 시간순으로 고른 0 기반 인덱스를 반환한다."""
    ordered = sorted(enumerate(intervals), key=lambda item: item[1][1])
    ends = [end for _, (_, end, _) in ordered]
    best = [0] * (len(ordered) + 1)
    compatible = [0] * (len(ordered) + 1)
    for i, (_, (start, end, value)) in enumerate(ordered, 1):
        if start >= end:
            raise ValueError("시작 시각은 끝 시각보다 작아야 합니다.")
        # 앞의 i-1개 중 start와 같거나 더 일찍 끝나는 구간들의 개수.
        compatible[i] = bisect_right(ends, start, 0, i - 1)
        best[i] = max(best[i - 1], best[compatible[i]] + value)

    selected = []
    i = len(ordered)
    while i > 0:
        if best[i] == best[i - 1]:
            i -= 1
        else:
            selected.append(ordered[i - 1][0])
            i = compatible[i]
    selected.reverse()
    return best[-1], selected


def main() -> None:
    read = sys.stdin.buffer.readline
    count = int(read())
    intervals = []
    for _ in range(count):
        start, end, participants = map(int, read().split())
        intervals.append((start, end, participants))
    value, _ = weighted_interval_schedule(intervals)
    print(value)


if __name__ == "__main__":
    main()
