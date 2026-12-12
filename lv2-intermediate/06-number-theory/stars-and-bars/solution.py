"""중복순열과 중복조합. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from math import comb


def solve(n, k):
    if n < 0 or k < 1:
        raise ValueError("n ≥ 0, k ≥ 1")
    return [k**n, comb(n + k - 1, k - 1)]


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
