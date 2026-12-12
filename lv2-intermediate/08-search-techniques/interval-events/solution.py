"""구간 분할과 좌표 이벤트. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from collections import Counter


def solve(intervals):
    event = Counter()
    for l, r in intervals:
        if l > r:
            raise ValueError("왼쪽 끝이 더 큽니다")
        event[l] += 1
        event[r] -= 1
    last = min(event, default=0)
    active = 0
    length = [0] * (len(intervals) + 1)
    for x in sorted(event):
        length[active] += x - last
        active += event[x]
        last = x
    return length


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
