"""사전순 K번째 문자열을 앞에서부터 복원한다. 직접 실행 형식은 백준 1256."""
import sys


def kth_az(a_count: int, z_count: int, k: int) -> str | None:
    """a와 z를 정해진 개수만큼 쓴 문자열 중 1부터 센 k번째. 범위 밖이면 None."""
    if a_count < 0 or z_count < 0:
        raise ValueError("문자 개수는 0 이상이어야 합니다")
    if k < 1:
        return None

    # count[a][z]: 글자가 a개, z개 남은 경우의 수를 최초 k까지만 기록한다.
    count = [[1] * (z_count + 1) for _ in range(a_count + 1)]
    for a in range(1, a_count + 1):
        for z in range(1, z_count + 1):
            count[a][z] = min(k, count[a - 1][z] + count[a][z - 1])
    if k > count[a_count][z_count]:
        return None

    prefix = []
    while a_count and z_count:
        left = count[a_count - 1][z_count]
        if k <= left:
            prefix.append("a")
            a_count -= 1
        else:
            k -= left
            prefix.append("z")
            z_count -= 1
    return "".join(prefix) + "a" * a_count + "z" * z_count


def kth_binary_at_most(n: int, max_ones: int, k: int) -> str | None:
    """길이 n, 1의 개수 max_ones 이하인 비트열 중 1부터 센 k번째. 앞쪽 0도 유지한다."""
    if n < 0 or max_ones < 0:
        raise ValueError("길이와 1의 개수 한도는 0 이상이어야 합니다")
    if k < 1:
        return None

    budget = min(max_ones, n)
    # count[r][b]: r자리에서 1을 최대 b개 쓸 수 있는 경우의 수.
    count = [[1] * (budget + 1) for _ in range(n + 1)]
    for r in range(1, n + 1):
        for b in range(1, budget + 1):
            count[r][b] = min(k, count[r - 1][b] + count[r - 1][b - 1])
    if k > count[n][budget]:
        return None

    digits = []
    for remaining in range(n, 0, -1):
        zeros_first = count[remaining - 1][budget]
        if k <= zeros_first:
            digits.append("0")
        else:
            k -= zeros_first
            digits.append("1")
            budget -= 1
    return "".join(digits)


def main() -> None:
    a_count, z_count, k = map(int, sys.stdin.readline().split())
    word = kth_az(a_count, z_count, k)
    print(-1 if word is None else word)


if __name__ == "__main__":
    main()
