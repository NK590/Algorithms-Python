"""부분집합 분할 DP와 3ⁿ 전이. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(cost):
    if not cost or len(cost) & (len(cost) - 1):
        raise ValueError("부분집합 전체의 비용이 필요합니다")
    dp = [0] * len(cost)
    for mask in range(1, len(cost)):
        best = cost[mask]
        t = mask
        while t:
            if t & (mask & -mask):
                best = min(best, cost[t] + dp[mask ^ t])
            t = (t - 1) & mask
        dp[mask] = best
    return dp[-1]


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
