"""순열의 사이클 분해. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(p):
    n = len(p)
    if set(p) != set(range(n)):
        raise ValueError("0 기반 순열이 필요합니다")
    seen = [False] * n
    lengths = []
    for i in range(n):
        if seen[i]:
            continue
        size = 0
        while not seen[i]:
            seen[i] = True
            size += 1
            i = p[i]
        lengths.append(size)
    return [lengths, n - len(lengths)]


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
