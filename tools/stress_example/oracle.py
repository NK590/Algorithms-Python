"""모든 부분 수열을 확인하는 작은 입력용 정답 코드."""

from itertools import combinations, pairwise

n = int(input())
a = list(map(int, input().split()))
assert len(a) == n and 1 <= n <= 12 and min(a) >= 1
for k in range(n, 0, -1):
    if any(all(x < y for x, y in pairwise(b)) for b in combinations(a, k)):
        print(k)
        break
