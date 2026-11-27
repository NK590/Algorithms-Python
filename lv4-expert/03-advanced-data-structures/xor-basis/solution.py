"""XOR 선형 기저. 직접 실행은 백준 13709 형식으로 부분집합 XOR의 최댓값을 출력한다."""
import sys


class XorBasis:
    """음이 아닌 정수를 차례로 삽입하며 GF(2) 위의 선형 독립 기저를 유지한다."""

    def __init__(self):
        self._rows: dict[int, tuple[int, int]] = {}
        self._independent_indices: list[int] = []
        self._count = 0

    @property
    def rank(self) -> int:
        return len(self._rows)

    def _reduce(self, value: int) -> tuple[int, int]:
        if value < 0:
            raise ValueError("XOR 기저는 음이 아닌 정수를 받습니다")
        witness = 0
        while value:
            row = self._rows.get(value.bit_length() - 1)
            if row is None:
                break
            value ^= row[0]
            witness ^= row[1]
        return value, witness

    def add(self, value: int) -> bool:
        """독립이면 행을 추가하고 True를 반환한다. 종속인 입력도 삽입 순번에 포함한다."""
        rest, witness = self._reduce(value)
        if rest:
            # 증명용 마스크에는 독립 입력만 담아 길이를 rank 이하로 유지한다.
            witness |= 1 << self.rank
            self._independent_indices.append(self._count)
            self._rows[rest.bit_length() - 1] = (rest, witness)
        self._count += 1
        return rest != 0

    def represent(self, target: int) -> list[int] | None:
        """XOR하면 target이 되는 입력 인덱스(0부터)를 반환한다. 불가능하면 None."""
        rest, witness = self._reduce(target)
        if rest:
            return None
        return [index for i, index in enumerate(self._independent_indices) if witness >> i & 1]

    def max_subset_xor(self) -> int:
        """공집합을 포함한 모든 부분집합의 XOR 중 최댓값을 반환한다."""
        result = 0
        for pivot in range(max(self._rows, default=-1), -1, -1):
            row = self._rows.get(pivot)
            if row is not None:
                result = max(result, result ^ row[0])
        return result


def main() -> None:
    data = iter(map(int, sys.stdin.read().split()))
    n = next(data)
    basis = XorBasis()
    for _ in range(n):
        basis.add(next(data))
    print(basis.max_subset_xor())


if __name__ == "__main__":
    main()
