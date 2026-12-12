"""큰 정수의 비트로 합과 양팔저울의 무게 차를 기록한다."""
import sys


def subset_sums(weights: list[int], limit: int) -> int:
    """0..limit의 가능한 합을 1로 표시한 정수. 각 추는 한 번만 쓴다."""
    if limit < 0 or any(w < 0 for w in weights):
        raise ValueError("음수는 지원하지 않습니다")
    mask = (1 << (limit + 1)) - 1
    bits = 1
    for w in weights:
        if w <= limit:
            bits = (bits | (bits << w)) & mask
    return bits


def measurable(weights: list[int], marbles: list[int]) -> list[bool]:
    """왼쪽 무게 - 오른쪽 무게를 합계만큼 옮겨 음수도 기록한다."""
    if any(w < 0 for w in weights):
        raise ValueError("추의 무게는 음수일 수 없습니다")
    offset = sum(weights)
    bits = 1 << offset
    for w in weights:
        bits |= (bits << w) | (bits >> w)
    return [0 <= x <= offset and bool((bits >> (offset + x)) & 1) for x in marbles]


def main():
    read = sys.stdin.readline
    read()
    weights = list(map(int, read().split()))
    read()
    result = measurable(weights, list(map(int, read().split())))
    print(*("Y" if ok else "N" for ok in result))


if __name__ == "__main__":
    main()
