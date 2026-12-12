"""두 후보에서 처음 다른 문자까지 비교해 최소 순환 이동의 첫 인덱스를 찾는다."""


def minimum_rotation(text: str) -> int:
    n = len(text)
    if not n:
        return 0
    doubled = text + text
    i, j, k = 0, 1, 0
    while i < n and j < n and k < n:
        x, y = doubled[i + k], doubled[j + k]
        if x == y:
            k += 1
            continue
        if x > y:
            i += k + 1
            if i == j:
                i += 1
        else:
            j += k + 1
            if i == j:
                j += 1
        k = 0
    return min(i, j)


def canonical(text: str) -> str:
    i = minimum_rotation(text)
    return text[i:] + text[:i]


if __name__ == "__main__":
    print(minimum_rotation(input()))
