"""정수 가중치 일반 그래프의 최대 가중치 매칭.

원시-쌍대 블로섬. 매 사건마다 모든 간선을 다시 보는 교육용 구현.
원래 정점의 mate와 수축한 홀수 사이클의 자식 순서를 함께 유지한다.
"""
import sys


class _Block:
    def __init__(self, vertices, children=(), cycle=()):
        self.vertices = vertices
        self.children = children
        self.cycle = cycle  # cycle[i]는 자식 i에서 다음 자식으로 가는 실제 간선
        self.base = vertices[0] if not children else children[0].base
        self.z = 0

    def expose(self, v, mate):
        """블록 내부에서 v만 짝이 없게 만든다. 바깥쪽 간선은 호출자가 연결한다."""
        if self.base == v:
            return
        k = next(i for i, child in enumerate(self.children) if v in child.vertices)
        self.children = self.children[k:] + self.children[:k]
        self.cycle = self.cycle[k:] + self.cycle[:k]
        self.children[0].expose(v, mate)
        for j in range(1, len(self.children), 2):
            a, b = self.cycle[j]
            self.children[j].expose(a, mate)
            self.children[j + 1].expose(b, mate)
            mate[a], mate[b] = b, a
        self.base = v


class _Search:
    def __init__(self, n, edges):
        self.edges = edges
        self.mate = [-1] * n
        self.top = [_Block([i]) for i in range(n)]
        self.y = [max(edges.values(), default=0)] * n

    def _path(self, block):
        """바깥 블록에서 뿌리까지 올라가는 실제 방향 간선들."""
        path = []
        while self.mate[block.base] != -1:
            b = self.mate[block.base]
            parent, inside = self.entry[self.top[b]]
            path.extend([(block.base, b), (inside, parent)])
            block = self.top[parent]
        return path, block

    def _augment_side(self, vertex, path):
        for i in range(0, len(path), 2):
            self.top[vertex].expose(vertex, self.mate)
            inner, parent = path[i + 1]
            self.top[inner].expose(inner, self.mate)
            self.mate[inner], self.mate[parent] = parent, inner
            vertex = parent
        self.top[vertex].expose(vertex, self.mate)

    def _join(self, u, v):
        a, root_a = self._path(self.top[u])
        b, root_b = self._path(self.top[v])
        if root_a is not root_b:
            self._augment_side(u, a)
            self._augment_side(v, b)
            self.mate[u], self.mate[v] = v, u
            return True
        # 같은 나무의 두 경로에서 공통 꼬리를 빼면 홀수 사이클이 남는다.
        while a and b and a[-1] == b[-1]:
            a.pop()
            b.pop()
        cycle = [(j, i) for i, j in reversed(a)] + [(u, v)] + b
        children = [self.top[i] for i, _ in cycle]
        vertices = [x for child in children for x in child.vertices]
        flower = _Block(vertices, children, cycle)
        for child in children:
            self.outer.discard(child)
            self.entry.pop(child, None)
        for x in vertices:
            self.top[x] = flower
        self.outer.add(flower)
        return False

    def _expand(self, flower):
        edge = self.entry.pop(flower)
        children = flower.children
        for child in children:
            for v in child.vertices:
                self.top[v] = child
        # 진입 자식에서 0번 자식까지 짝수 길이인 쪽만 교대 숲에 붙인다.
        i = children.index(self.top[edge[1]])
        direction = 1 if i % 2 else -1
        self.entry[children[i]] = edge
        while i:
            mid = (i + direction) % len(children)
            self.outer.add(children[mid])
            i = (mid + direction) % len(children)
            self.entry[children[i]] = (flower.cycle[mid] if direction == 1
                                       else flower.cycle[i][::-1])

    def stage(self):
        self.outer = {self.top[v] for v, m in enumerate(self.mate) if m == -1}
        self.entry = {}  # 안쪽 블록으로 들어오는 비매칭 간선
        if not self.outer:
            return False
        while True:
            delta = min(y for i, y in enumerate(self.y) if self.top[i] in self.outer)
            event = None
            for block in self.entry:
                if block.children and block.z // 2 < delta:
                    delta, event = block.z // 2, ("expand", block)
            for (u, v), w in self.edges.items():
                if self.top[u] not in self.outer:
                    u, v = v, u
                a, b = self.top[u], self.top[v]
                if a not in self.outer or a is b or b in self.entry:
                    continue
                slack = self.y[u] + self.y[v] - 2*w
                bound = slack // 2 if b in self.outer else slack
                if bound < delta:
                    delta, event = bound, ("edge", (u, v))

            for v, block in enumerate(self.top):
                if block in self.outer:
                    self.y[v] -= delta
                elif block in self.entry:
                    self.y[v] += delta
            for block in self.outer:
                if block.children:
                    block.z += 2*delta
            for block in self.entry:
                if block.children:
                    block.z -= 2*delta

            if event is None:  # 노출 정점의 y가 0, 상보 조건 완성
                return False
            kind, item = event
            if kind == "expand":
                self._expand(item)
                continue
            u, v = item
            b = self.top[v]
            if b in self.outer:
                if self._join(u, v):
                    return True
            else:
                self.entry[b] = (u, v)
                self.outer.add(self.top[self.mate[b.base]])


def max_weight_matching(n, edges):
    """(최대 가중치 합, 짝 번호 배열). 미매칭은 -1. 크기 우선 조건은 없다."""
    weights = {}
    for u, v, w in edges:
        if not (0 <= u < n and 0 <= v < n and isinstance(w, int)):
            raise ValueError("0 기반 정점과 정수 가중치가 필요합니다")
        if u == v or w <= 0:
            continue
        key = min(u, v), max(u, v)
        weights[key] = max(w, weights.get(key, 0))
    search = _Search(n, weights)
    while search.stage():
        pass
    total = sum(weights[i, j] for i, j in enumerate(search.mate) if j > i)
    return total, search.mate


if __name__ == "__main__":
    read = sys.stdin.readline
    n, m = map(int, read().split())
    graph = [tuple(map(int, read().split())) for _ in range(m)]
    print(max_weight_matching(n, graph)[0])
