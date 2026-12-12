"""행 트리의 각 노드에 열 트리를 저장한다. 합 질의와 점 대입."""
import sys


class SegmentTree2D:
    def __init__(self, grid):
        if not grid or not grid[0] or any(len(row) != len(grid[0]) for row in grid):
            raise ValueError("빈칸이 없는 직사각형이 필요합니다")
        self.h, self.w = h, w = len(grid), len(grid[0])
        self.tree = t = [[0] * (2 * w) for _ in range(2 * h)]
        for r, row in enumerate(grid, h):
            t[r][w:] = row
            for j in range(w - 1, 0, -1):
                t[r][j] = t[r][2*j] + t[r][2*j + 1]
        for i in range(h - 1, 0, -1):
            for j in range(1, 2 * w):
                t[i][j] = t[2*i][j] + t[2*i + 1][j]

    def assign(self, r, c, value):
        if not (0 <= r < self.h and 0 <= c < self.w):
            raise IndexError((r, c))
        i, col = r + self.h, c + self.w
        delta = value - self.tree[i][col]
        while i:
            j = col
            while j:
                self.tree[i][j] += delta
                j //= 2
            i //= 2

    def _row_sum(self, i, left, right):
        row = self.tree[i]
        left += self.w
        right += self.w
        total = 0
        while left < right:
            if left & 1:
                total += row[left]
                left += 1
            if right & 1:
                right -= 1
                total += row[right]
            left //= 2
            right //= 2
        return total

    def query(self, r1, c1, r2, c2):
        """[r1,r2) × [c1,c2)의 합."""
        if not (0 <= r1 <= r2 <= self.h and 0 <= c1 <= c2 <= self.w):
            raise IndexError("직사각형의 범위를 확인하세요")
        a, b = r1 + self.h, r2 + self.h
        total = 0
        while a < b:
            if a & 1:
                total += self._row_sum(a, c1, c2)
                a += 1
            if b & 1:
                b -= 1
                total += self._row_sum(b, c1, c2)
            a //= 2
            b //= 2
        return total


def main():
    read = sys.stdin.readline
    n, m = map(int, read().split())
    tree = SegmentTree2D([list(map(int, read().split())) for _ in range(n)])
    for _ in range(m):
        op, x, y, *rest = map(int, read().split())
        if op == 0:
            tree.assign(x - 1, y - 1, rest[0])
        else:
            print(tree.query(x - 1, y - 1, *rest))


if __name__ == "__main__":
    main()
