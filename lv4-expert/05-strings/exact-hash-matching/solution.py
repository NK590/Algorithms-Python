"""해시 충돌과 결정적 문자열 검증. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(text, pattern, mod):
    n, m = len(text), len(pattern)
    if not m:
        return list(range(n + 1))
    if m > n:
        return []
    target = val = 0
    for i in range(m):
        target = (257 * target + ord(pattern[i])) % mod
        val = (257 * val + ord(text[i])) % mod
    power = pow(257, m - 1, mod)
    ans = []
    for i in range(n - m + 1):
        if val == target and text.startswith(pattern, i):
            ans.append(i)
        if i + m < n:
            val = ((val - ord(text[i]) * power) * 257 + ord(text[i + m])) % mod
    return ans


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
