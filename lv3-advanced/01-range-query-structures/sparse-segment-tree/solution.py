"""희소 세그먼트 트리. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(limit, ops):
    if limit < 1:
        raise ValueError("양의 범위가 필요합니다")
    base = 1 << (limit - 1).bit_length()
    t, ans = {}, []
    for op, a, b in ops:
        if op == "add" and 0 <= a < limit:
            i = a + base
            while i:
                t[i] = t.get(i, 0) + b
                i //= 2
        elif op == "sum" and 0 <= a <= b <= limit:
            a, b = a + base, b + base
            total = 0
            while a < b:
                if a % 2:
                    total += t.get(a, 0)
                    a += 1
                if b % 2:
                    b -= 1
                    total += t.get(b, 0)
                a //= 2
                b //= 2
            ans.append(total)
        else:
            raise ValueError("명령과 범위를 확인하세요")
    return ans


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
