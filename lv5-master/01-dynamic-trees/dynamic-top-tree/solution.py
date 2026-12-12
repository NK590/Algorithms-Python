"""동적 탑 트리와 연결 성분의 지름. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(n, operations):
    parent = [-1] * n
    children = [set() for _ in range(n)]
    summary = [(0, 0)] * n

    def root(v):
        while parent[v] != -1:
            v = parent[v]
        return v

    def pull(u):
        height = diameter = 0
        for v in children[u]:
            h, d = summary[v]
            # v의 경계를 닫고 u로 연장한 뒤, u에서 다른 가지와 rake.
            diameter = max(diameter, d, height + 1 + h)
            height = max(height, h + 1)
        summary[u] = height, diameter

    def refresh(u):
        while u != -1:
            pull(u)
            u = parent[u]

    def expose(u):
        prev = -1
        while u != -1:
            p = parent[u]
            if p != -1:
                children[p].remove(u)
                children[u].add(p)
            parent[u] = prev
            prev, u = u, p
        refresh(prev)

    answers = []
    for action, u, *args in operations:
        if action == "diameter":
            answers.append(summary[root(u)][1])
            continue
        (v,) = args
        if action == "link":
            if root(u) == root(v):
                raise ValueError("cycle")
            expose(u)
            children[v].add(u)
            parent[u] = v
            refresh(v)
        elif action == "cut":
            if parent[v] == u:
                u, v = v, u
            if parent[u] != v:
                raise ValueError("missing edge")
            children[v].remove(u)
            parent[u] = -1
            refresh(v)
        else:
            raise ValueError(action)
    return answers


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
