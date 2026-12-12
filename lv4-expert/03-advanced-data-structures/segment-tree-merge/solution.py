"""동적 세그먼트 트리 병합. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(parent, colors):
    vals = sorted(set(colors))
    ranks = {x: i for i, x in enumerate(vals)}
    width = max(1, len(vals).bit_length())

    def join(left, right):
        best = max(t[2] for t in (left, right) if t)
        return [left, right, best]

    def single(k, b):
        if b < 0:
            return [None, None, (1, -k)]
        t = single(k, b - 1)
        return join(None, t) if k >> b & 1 else join(t, None)

    def merge(x, y, b):
        if not x or not y:
            return x or y
        if b < 0:
            x[2] = (x[2][0] + y[2][0], x[2][1])
            return x
        return join(merge(x[0], y[0], b - 1), merge(x[1], y[1], b - 1))

    children = [[] for _ in parent]
    for i in range(1, len(parent)):
        children[parent[i]].append(i)
    order = [0]
    for u in order:
        order.extend(children[u])
    trees = [single(ranks[x], width - 1) for x in colors]
    ans = [None] * len(parent)
    for v in reversed(order):
        count, neg = trees[v][2]
        ans[v] = [vals[-neg], count]
        if v:
            p = parent[v]
            trees[p] = merge(trees[p], trees[v], width - 1)
            trees[v] = None
    return ans


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
