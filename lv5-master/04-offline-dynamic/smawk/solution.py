"""SMAWK와 완전 단조 행렬. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def minima(m, n, value):
    ans = [None] * m

    def search(rows, cols):
        if not rows:
            return
        keep = []
        for c in cols:
            while keep:
                r = rows[len(keep) - 1]
                if value(r, c) >= value(r, keep[-1]):
                    break
                keep.pop()
            if len(keep) < len(rows):
                keep.append(c)
        search(rows[1::2], keep)
        pos = {c: i for i, c in enumerate(keep)}
        left = 0
        for i in range(0, len(rows), 2):
            right = pos[ans[rows[i + 1]]] if i + 1 < len(rows) else len(keep) - 1
            r = rows[i]
            ans[r] = min(keep[left : right + 1], key=lambda c: value(r, c))
            left = right

    search(list(range(m)), range(n))
    return ans


def solve(a):
    return minima(len(a), len(a[0]), lambda r, c: a[r][c]) if a else []


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
