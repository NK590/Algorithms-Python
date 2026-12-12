"""모든 원래 정점을 보존하는 확장 블록-단절점 숲과 정점 삭제 질의."""
import sys

# bundle: vertex-biconnected-components
from pathlib import Path
from runpy import run_path

_group = Path(__file__).resolve().parents[1]
blocks = run_path(str(_group / "vertex-biconnected-components/solution.py"))["blocks"]
# end bundle


def block_cut_forest(n, edges):
    parts = blocks(n, edges)
    adj = [[] for _ in range(n + len(parts))]
    for node, part in enumerate(parts, n):
        for v in {v for i in part for v in edges[i]}:
            adj[node].append(v)
            adj[v].append(node)
    return adj


class RemovalQueries:
    """u,v가 정점 x를 지운 뒤에도 연결되어 있는지 검사한다."""

    def __init__(self, n, edges):
        self.adj = adj = block_cut_forest(n, edges)
        size = len(adj)
        self.depth = [0] * size
        self.root = [-1] * size
        parent = list(range(size))
        for r in range(n):
            if self.root[r] != -1:
                continue
            self.root[r] = r
            todo = [r]
            while todo:
                u = todo.pop()
                for v in adj[u]:
                    if v != parent[u]:
                        parent[v] = u
                        self.depth[v] = self.depth[u] + 1
                        self.root[v] = r
                        todo.append(v)
        self.up = [parent]
        for _ in range(1, size.bit_length()):
            prev = self.up[-1]
            self.up.append([prev[v] for v in prev])

    def _distance(self, a, b):
        total = self.depth[a] + self.depth[b]
        if self.depth[a] < self.depth[b]:
            a, b = b, a
        gap = self.depth[a] - self.depth[b]
        for i, row in enumerate(self.up):
            if gap >> i & 1:
                a = row[a]
        if a != b:
            for row in reversed(self.up):
                if row[a] != row[b]:
                    a, b = row[a], row[b]
            a = self.up[0][a]
        return total - 2 * self.depth[a]

    def connected_without(self, u, v, x):
        if u == x or v == x or self.root[u] != self.root[v]:
            return False
        if self.root[x] != self.root[u]:
            return True
        return self._distance(u, v) != self._distance(u, x) + self._distance(x, v)


def main():
    read = sys.stdin.readline
    n, m, q = map(int, read().split())
    tree = RemovalQueries(n, [tuple(map(int, read().split())) for _ in range(m)])
    for _ in range(q):
        print(int(tree.connected_without(*map(int, read().split()))))


if __name__ == "__main__":
    main()
