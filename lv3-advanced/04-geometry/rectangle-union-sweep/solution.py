"""축 정렬 직사각형의 합집합 넓이. 직접 실행은 백준 7626의 x1 x2 y1 y2 형식."""
from collections.abc import Iterable, Iterator
from itertools import groupby
from operator import itemgetter
import sys


def rectangle_union_area(rectangles: Iterable[tuple[int, int, int, int]]) -> int:
    """각 직사각형은 (x1, y1, x2, y2). 정수 좌표와 넓이가 0인 직사각형을 허용한다."""
    events = []
    endpoints = set()
    for x1, y1, x2, y2 in rectangles:
        if x1 > x2 or y1 > y2:
            raise ValueError("왼쪽 아래와 오른쪽 위 꼭짓점 순서로 입력하세요")
        if x1 == x2 or y1 == y2:
            continue
        events.append((x1, 1, y1, y2))
        events.append((x2, -1, y1, y2))
        endpoints.update((y1, y2))
    if not events:
        return 0

    ys = sorted(endpoints)
    del endpoints
    index = {value: i for i, value in enumerate(ys)}
    for i, (x, delta, y1, y2) in enumerate(events):
        events[i] = (x, delta, index[y1], index[y2])
    del index
    gaps = len(ys) - 1
    # 높이가 ceil(log2(gaps))인 완전 이진 트리까지 담을 수 있는 배열 크기.
    tree_size = 2 << (gaps - 1).bit_length()
    cover = [0] * tree_size
    length = [0] * tree_size

    def update(node: int, left: int, right: int, low: int, high: int, delta: int) -> None:
        if low <= left and right <= high:
            cover[node] += delta
        else:
            mid = (left + right) // 2
            if low < mid:
                update(2 * node, left, mid, low, high, delta)
            if mid < high:
                update(2 * node + 1, mid, right, low, high, delta)
        if cover[node] > 0:
            length[node] = ys[right] - ys[left]
        elif right - left == 1:
            length[node] = 0
        else:
            length[node] = length[2 * node] + length[2 * node + 1]

    events.sort(key=itemgetter(0))
    area = 0
    previous_x = events[0][0]
    for x, batch in groupby(events, key=itemgetter(0)):
        area += (x - previous_x) * length[1]
        for _, delta, low, high in batch:
            update(1, 0, gaps, low, high, delta)
        previous_x = x
    return area


def _read_rectangles() -> Iterator[tuple[int, int, int, int]]:
    read = sys.stdin.readline
    for _ in range(int(read())):
        x1, x2, y1, y2 = map(int, read().split())
        yield x1, y1, x2, y2


def main() -> None:
    print(rectangle_union_area(_read_rectangles()))


if __name__ == "__main__":
    main()
