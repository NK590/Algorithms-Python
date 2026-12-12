"""비둘기집 원리와 배수 구간. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(values):
    n = len(values)
    if not n:
        raise ValueError("빈 수열에는 구간이 없습니다")
    first = [-1] * n
    first[0] = 0
    r = 0
    for j, x in enumerate(values, 1):
        r = (r + x) % n
        if first[r] >= 0:
            return [first[r], j]
        first[r] = j


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
