"""부분집합·상위집합의 합과 역변환. 직접 실행은 백준 18719 Binomial 형식이다."""
import operator
import sys
from collections.abc import Sequence


def zeta_transform(table: list[int], *, supersets: bool = False, inverse: bool = False) -> None:
    """길이 2^B 표를 제자리에서 변환한다. inverse=True이면 해당 방향의 변환을 되돌린다."""
    size = len(table)
    if size == 0 or size & (size - 1):
        raise ValueError("표의 길이는 1 이상의 2의 거듭제곱이어야 합니다")

    bits = range(size.bit_length() - 1)
    combine = operator.sub if inverse else operator.add
    for bit in reversed(bits) if inverse else bits:
        step = 1 << bit
        # 각 블록에서 이번 비트가 0인 절반과 1인 절반의 대응 항끼리 결합한다.
        destination = 0 if supersets else step
        offset = step if supersets else -step
        for block in range(0, size, 2 * step):
            start = block + destination
            for mask in range(start, start + step):
                table[mask] = combine(table[mask], table[mask + offset])


def bitwise_convolution(left: Sequence[int], right: Sequence[int], operation: str) -> list[int]:
    """OR 또는 AND가 각 마스크가 되는 두 원소의 계수 곱의 합을 구한다."""
    if len(left) != len(right) or operation not in ("or", "and"):
        raise ValueError("표의 길이가 같아야 하고 연산은 'or' 또는 'and'여야 합니다")
    a, b = list(left), list(right)
    supersets = operation == "and"
    zeta_transform(a, supersets=supersets)
    zeta_transform(b, supersets=supersets)
    for mask in range(len(a)):
        a[mask] *= b[mask]
    zeta_transform(a, supersets=supersets, inverse=True)
    return a


def count_odd_binomial_pairs(values: Sequence[int]) -> int:
    """이항계수 C(values[i], values[j])가 홀수인 순서쌍 수를 구한다. i=j도 포함한다."""
    if not values:
        return 0
    if min(values) < 0:
        raise ValueError("마스크는 음수가 될 수 없습니다")
    size = 1 << max(values).bit_length()
    freq = [0] * size
    for value in values:
        freq[value] += 1
    totals = freq.copy()
    zeta_transform(totals)
    return sum(count * subtotal for count, subtotal in zip(freq, totals) if count)


def main() -> None:
    # 테스트 케이스를 하나씩 읽어 여러 케이스의 빈도 표가 동시에 남지 않게 한다.
    tokens = (int(token) for line in sys.stdin.buffer for token in line.split())
    cases = next(tokens)
    for _ in range(cases):
        n = next(tokens)
        print(count_odd_binomial_pairs([next(tokens) for _ in range(n)]))


if __name__ == "__main__":
    main()
