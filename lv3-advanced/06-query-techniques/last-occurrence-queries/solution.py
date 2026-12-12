"""마지막 등장 위치 쿼리. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(a, queries):
    ends = [[] for _ in range(len(a) + 1)]
    for i, (l, r) in enumerate(queries):
        ends[r].append((l, i))
    bit = [0] * (len(a) + 1)

    def add(i, d):
        while i < len(bit):
            bit[i] += d
            i += i & -i

    result, last = [0] * len(queries), {}
    for r, batch in enumerate(ends):
        if r:
            v = a[r - 1]
            if v in last:
                add(last[v], -1)
            last[v] = r
            add(r, 1)
        for l, i in batch:
            count = len(last)
            while l:
                count -= bit[l]
                l -= l & -l
            result[i] = count
    return result


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
