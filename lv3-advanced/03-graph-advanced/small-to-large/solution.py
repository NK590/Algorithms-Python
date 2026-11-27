"""집합 번호를 유지하며 작은 집합을 큰 집합에 병합한다. CLI는 백준 28277 형식이다."""
from collections.abc import Iterable
import sys


class SetCollection:
    """각 번호에 독립된 정수 집합을 보관한다. 번호는 0부터 시작한다."""

    def __init__(self, groups: Iterable[Iterable[int]]):
        self._sets = [set(group) for group in groups]

    def merge_into(self, target: int, source: int) -> None:
        """target은 두 집합의 합집합이 되고 source는 비워진다. 같은 번호면 그대로 둔다."""
        if target == source:
            return
        larger, smaller = self._sets[target], self._sets[source]
        if len(larger) < len(smaller):
            larger, smaller = smaller, larger
        larger.update(smaller)
        self._sets[target] = larger
        self._sets[source] = set()

    def size(self, index: int) -> int:
        return len(self._sets[index])


def main() -> None:
    read = sys.stdin.readline
    n, q = map(int, read().split())
    groups = SetCollection(map(int, read().split()[1:]) for _ in range(n))
    for _ in range(q):
        command = list(map(int, read().split()))
        if command[0] == 1:
            groups.merge_into(command[1] - 1, command[2] - 1)
        else:
            print(groups.size(command[1] - 1))


if __name__ == "__main__":
    main()
