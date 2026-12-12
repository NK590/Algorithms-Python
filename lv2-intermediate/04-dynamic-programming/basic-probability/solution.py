"""조건부 확률과 기댓값. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""

from fractions import Fraction
from math import comb


def solve(r, b, k):
    if min(r, b, k) < 0 or not r + b or k > r + b:
        raise ValueError("추출 개수와 모집단을 확인하세요")
    hit = 1 - Fraction(comb(b, k), comb(r + b, k))
    return [str(hit), str(Fraction(k * r, r + b))]


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
