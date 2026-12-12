"""백준 12015 형식으로 중복이 많은 양의 수열을 생성한다."""


def encode(a):
    return f"{len(a)}\n" + " ".join(map(str, a)) + "\n"


def generate(rng):
    return encode([rng.randint(1, 5) for _ in range(rng.randint(1, 12))])


def shrink(data):
    a = list(map(int, data.split()))[1:]
    if len(a) > 1:
        for i in range(len(a)):
            yield encode(a[:i] + a[i + 1 :])
    for i, x in enumerate(a):
        if x > 1:
            yield encode([*a[:i], 1, *a[i + 1 :]])
