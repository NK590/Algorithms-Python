"""반례 실습용 오답. 같은 값도 증가로 센다."""

from bisect import bisect_right

input()
tails = []
for x in map(int, input().split()):
    i = bisect_right(tails, x)
    if i == len(tails):
        tails.append(x)
    else:
        tails[i] = x
print(len(tails))
