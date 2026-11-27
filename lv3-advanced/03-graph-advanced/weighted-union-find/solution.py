"""정수의 차이 제약을 추가하고 두 원소의 차이를 질의한다. CLI는 백준 3830 형식이다."""
import sys


class WeightedUnionFind:
    """delta[x] = value[x] - value[parent[x]]. 원소 번호는 0부터 시작한다."""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.delta = [0] * n

    def find(self, x: int) -> tuple[int, int]:
        """(루트, value[x] - value[루트])를 반환하고 방문한 경로를 압축한다."""
        path = []
        root = x
        while self.parent[root] != root:
            path.append(root)
            root = self.parent[root]
        offset = 0
        for vertex in reversed(path):
            offset += self.delta[vertex]
            self.parent[vertex] = root
            self.delta[vertex] = offset
        return root, offset

    def constrain(self, a: int, b: int, difference: int) -> bool:
        """value[b] - value[a] = difference를 반영한다. 앞선 조건과 모순이면 False."""
        ra, da = self.find(a)
        rb, db = self.find(b)
        if ra == rb:
            return db - da == difference
        root_gap = difference + da - db  # value[rb] - value[ra]
        if self.size[ra] < self.size[rb]:
            self.parent[ra] = rb
            self.delta[ra] = -root_gap
            self.size[rb] += self.size[ra]
        else:
            self.parent[rb] = ra
            self.delta[rb] = root_gap
            self.size[ra] += self.size[rb]
        return True

    def difference(self, a: int, b: int) -> int | None:
        """연결되어 있으면 value[b] - value[a], 분리되어 있으면 None."""
        ra, da = self.find(a)
        rb, db = self.find(b)
        return db - da if ra == rb else None


def main() -> None:
    read = sys.stdin.readline
    while header := read():
        n, q = map(int, header.split())
        if n == q == 0:
            break
        union_find = WeightedUnionFind(n)
        for _ in range(q):
            op, a_text, b_text, *weight = read().split()
            a, b = int(a_text) - 1, int(b_text) - 1
            if op == "!":
                union_find.constrain(a, b, int(weight[0]))
            else:
                answer = union_find.difference(a, b)
                print("UNKNOWN" if answer is None else answer)


if __name__ == "__main__":
    main()
