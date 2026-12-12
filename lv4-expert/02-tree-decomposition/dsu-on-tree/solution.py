"""DSU on Tree와 빈도 바구니. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from collections import Counter


def solve(parent, colors):
    n = len(parent)
    kids = [[] for _ in parent]
    for i in range(1, n):
        kids[parent[i]].append(i)
    stack, tour = [0], []
    while stack:
        v = stack.pop()
        tour.append(v)
        stack.extend(kids[v])
    tin = {v: i for i, v in enumerate(tour)}
    size = [1] * n
    for v in reversed(tour[1:]):
        size[parent[v]] += size[v]
    freq = Counter()

    def change(v, delta):
        for i in range(tin[v], tin[v] + size[v]):
            c = colors[tour[i]]
            freq[c] += delta
            if not freq[c]:
                del freq[c]

    tasks, ans = [(0, True, False)], [0] * n
    while tasks:
        v, keep, finish = tasks.pop()
        heavy = max(kids[v], key=size.__getitem__, default=None)
        if not finish:
            tasks.append((v, keep, True))
            if heavy is not None:
                tasks.append((heavy, True, False))
            tasks.extend((u, False, False) for u in kids[v] if u != heavy)
        else:
            for u in kids[v]:
                if u != heavy:
                    change(u, 1)
            freq[colors[v]] += 1
            ans[v] = len(freq)
            if not keep:
                change(v, -1)
    return ans


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
