"""무방향 숲의 각 성분을 순환 오일러 투어 하나로 유지한다."""
import random
import sys


class _Node:
    def __init__(self, priority, value=0):
        self.priority = priority
        self.value = self.total = value
        self.size = 1
        self.left = self.right = self.parent = None

    def pull(self):
        self.size, self.total = 1, self.value
        for child in (self.left, self.right):
            if child:
                child.parent = self
                self.size += child.size
                self.total += child.total


def _merge(a, b):
    if not a or not b:
        root = a or b
    elif a.priority > b.priority:
        a.right = _merge(a.right, b)
        root = a
    else:
        b.left = _merge(a, b.left)
        root = b
    if root:
        root.parent = None
        root.pull()
    return root


def _split(t, k):
    """앞 k개와 나머지로 분리. 반환하는 두 루트의 부모는 없다."""
    if not t:
        return None, None
    t.parent = None
    left = t.left.size if t.left else 0
    if k <= left:
        a, t.left = _split(t.left, k)
        t.pull()
        return a, t
    t.right, b = _split(t.right, k - left - 1)
    t.pull()
    return t, b


def _locate(t):
    index = t.left.size if t.left else 0
    while t.parent:
        p = t.parent
        if p.right is t:
            index += 1 + (p.left.size if p.left else 0)
        t = p
    return t, index


def _rotate(t):
    root, pos = _locate(t)
    a, b = _split(root, pos)
    return _merge(b, a)


class EulerTourForest:
    def __init__(self, values, seed=None):
        self.rng = random.Random(seed)
        self.vertex = [_Node(self.rng.getrandbits(64), x) for x in values]
        self.arc = {}

    def connected(self, u, v):
        return _locate(self.vertex[u])[0] is _locate(self.vertex[v])[0]

    def component_sum(self, u):
        return _locate(self.vertex[u])[0].total

    def assign(self, u, value):
        t = self.vertex[u]
        t.value = value
        while t:
            t.pull()
            t = t.parent

    def link(self, u, v):
        if self.connected(u, v):
            raise ValueError("사이클이 생깁니다")
        a, b = _rotate(self.vertex[u]), _rotate(self.vertex[v])
        uv = self.arc[u, v] = _Node(self.rng.getrandbits(64))
        vu = self.arc[v, u] = _Node(self.rng.getrandbits(64))
        _merge(_merge(a, uv), _merge(b, vu))

    def cut(self, u, v):
        if (u, v) not in self.arc:
            raise ValueError("존재하지 않는 간선입니다")
        # uv B vu A 로 회전하고 두 방향 토큰을 각각 제거한다.
        root = _rotate(self.arc.pop((u, v)))
        _, middle = _locate(self.arc.pop((v, u)))
        _, rest = _split(root, 1)
        _, tail = _split(rest, middle - 1)
        _split(tail, 1)


def main():
    read = sys.stdin.readline
    n, q = map(int, read().split())
    forest = EulerTourForest([1] * n)
    for _ in range(q):
        op, *args = read().split()
        u, v = map(int, args)
        if op == "link":
            forest.link(u, v)
        elif op == "cut":
            forest.cut(u, v)
        elif op == "ask":
            print(int(forest.connected(u, v)))
        else:
            raise ValueError(op)


if __name__ == "__main__":
    main()
