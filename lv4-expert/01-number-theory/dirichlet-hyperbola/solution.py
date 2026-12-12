"""디리클레 쌍곡선 방법. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(n):
    count = total = 0
    l = 1
    while l <= n:
        q = n // l
        r = n // q
        count += (r - l + 1) * q
        total += (l + r) * (r - l + 1) // 2 * q
        l = r + 1
    return [count, total]


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
