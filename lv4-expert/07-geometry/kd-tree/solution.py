"""2차원 정적 KD 트리. 점 번호로 자기 자신만 제외하고 제곱 거리를 최소화한다."""
import sys


class KDTree:
    def __init__(self, points):
        self.points = list(points)
        self.root = self._build(list(range(len(self.points))), 0)

    def _build(self, indices, axis):
        if not indices:
            return None
        indices.sort(key=lambda i: self.points[i][axis])
        mid = len(indices) // 2
        i = indices[mid]
        x, y = self.points[i]
        children = [self._build(indices[:mid], 1 - axis),
                    self._build(indices[mid + 1:], 1 - axis)]
        xmin = xmax = x
        ymin = ymax = y
        for child in children:
            if child:
                (a, b, c, d), _, _ = child
                xmin, ymin = min(xmin, a), min(ymin, b)
                xmax, ymax = max(xmax, c), max(ymax, d)
        return (xmin, ymin, xmax, ymax), i, children

    def nearest(self, point, exclude=None):
        """(최소 거리의 제곱, 가장 작은 원래 인덱스). 후보가 없으면 None."""
        x, y = point
        best = None

        def bound(node):
            (a, b, c, d), _, _ = node
            return max(a - x, 0, x - c)**2 + max(b - y, 0, y - d)**2

        def visit(node):
            nonlocal best
            if best is not None and bound(node) > best[0]:
                return
            _, i, children = node
            if i != exclude:
                u, v = self.points[i]
                candidate = ((u - x)**2 + (v - y)**2, i)
                if best is None or candidate < best:
                    best = candidate
            for child in sorted(filter(None, children), key=bound):
                visit(child)

        if self.root:
            visit(self.root)
        return best


def main():
    read = sys.stdin.readline
    for _ in range(int(read())):
        points = [tuple(map(int, read().split())) for _ in range(int(read()))]
        tree = KDTree(points)
        for i, p in enumerate(points):
            print(tree.nearest(p, i)[0])


if __name__ == "__main__":
    main()
