"""월시–하다마르 변환과 XOR 합성곱. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def transform(a):
    step = 1
    while step < len(a):
        for l in range(0, len(a), 2 * step):
            for i in range(l, l + step):
                x, y = a[i], a[i + step]
                a[i], a[i + step] = x + y, x - y
        step *= 2


def solve(a, b):
    n = len(a)
    if not n or n != len(b) or n & (n - 1):
        raise ValueError("길이는 같은 2의 거듭제곱")
    a, b = a.copy(), b.copy()
    transform(a)
    transform(b)
    c = [x * y for x, y in zip(a, b)]
    transform(c)
    return [x // n for x in c]


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
