"""목표한 순서쌍 수의 AB 문자열과, LIS·LDS 길이를 지정한 순열 구성.

직접 실행하면 백준 12970 형식의 N K를 읽고 AB 문자열 또는 -1을 출력한다.
"""
import sys


def make_ab(length: int, pairs: int) -> str | None:
    """A가 B보다 앞선 쌍이 pairs개인 길이 length의 문자열. 불가능하면 None."""
    if length < 0:
        raise ValueError("문자열 길이는 음수가 될 수 없습니다")
    a = length // 2
    b = length - a
    if not 0 <= pairs <= a * b:
        return None
    if length == 0:
        return ""

    full, remaining = divmod(pairs, b)
    if remaining == 0:
        return "A" * full + "B" * b + "A" * (a - full)
    return "A" * full + "B" * (b - remaining) + "A" + "B" * remaining + "A" * (a - full - 1)


def make_permutation(length: int, increasing: int, decreasing: int) -> list[int] | None:
    """가장 긴 증가·감소 부분 수열이 각각 지정한 길이인 1..length 순열. 양의 길이를 받는다."""
    if min(length, increasing, decreasing) < 1:
        raise ValueError("순열과 부분 수열의 길이는 모두 양수여야 합니다")
    if not increasing + decreasing - 1 <= length <= increasing * decreasing:
        return None

    result = []
    for blocks_left in range(increasing, 0, -1):
        used = len(result)
        # 이후의 블록마다 원소 하나를 남긴 범위에서 이번 블록을 가장 크게 만든다.
        size = min(decreasing, length - used - (blocks_left - 1))
        result.extend(range(used + size, used, -1))
    return result


def main() -> None:
    length, pairs = map(int, sys.stdin.readline().split())
    answer = make_ab(length, pairs)
    print(-1 if answer is None else answer)


if __name__ == "__main__":
    main()
