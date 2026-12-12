"""시뮬레이션 주기 건너뛰기. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(x, a, b, m, steps):
    if m <= 0 or steps < 0:
        raise ValueError("양의 법과 음이 아닌 시간이 필요합니다")
    x %= m
    first, order = {}, []
    while len(order) < steps:
        if x in first:
            i = first[x]
            return order[i + (steps - i) % (len(order) - i)]
        first[x] = len(order)
        order.append(x)
        x = (a * x + b) % m
    return x


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
