"""차분 제약 시스템. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(n, constraints):
    x = [0] * n
    for _ in range(n):
        changed = False
        for u, v, c in constraints:
            if x[v] > x[u] + c:
                x[v] = x[u] + c
                changed = True
        if not changed:
            return x
    return None if n else []


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
