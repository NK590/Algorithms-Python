"""접미사 트리의 간선 압축. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

import itertools


def build(text):
    n = len(text)
    sa = list(range(n))
    rank = list(map(ord, text))
    step = 1
    while step < n:
        pairs = [(r, rank[i + step] if i + step < n else -1) for i, r in enumerate(rank)]
        sa.sort(key=pairs.__getitem__)
        rank[sa[0]] = 0
        for u, v in itertools.pairwise(sa):
            rank[v] = rank[u] + (pairs[u] != pairs[v])
        step *= 2
    if n == 1:
        rank[0] = 0
    lcp = [0] * n
    h = 0
    for i, j in enumerate(rank):
        if not j:
            h = 0
            continue
        k = sa[j - 1]
        while max(i, k) + h < n and text[i + h] == text[k + h]:
            h += 1
        lcp[j] = h
        h = max(0, h - 1)
    nodes = [[0, 0, {}, False]]
    stack = [0]
    for pos, d in zip(sa, lcp):
        while nodes[stack[-1]][0] > d:
            child = stack.pop()
        parent = nodes[stack[-1]]
        if parent[0] < d:
            start = nodes[child][1]
            parent[2][text[start + parent[0]]] = len(nodes)
            stack.append(len(nodes))
            parent = [d, start, {text[start + d]: child}, False]
            nodes.append(parent)
        parent[2][text[pos + d]] = len(nodes)
        stack.append(len(nodes))
        nodes.append([n - pos, pos, {}, True])
    return nodes


def solve(text):
    nodes = build(text)
    return sum(nodes[v][0] - d for d, _, children, _ in nodes for v in children.values())


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
