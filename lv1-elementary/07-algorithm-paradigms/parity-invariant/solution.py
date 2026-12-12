"""불변량과 홀짝성. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(start, target):
    if len(start) != len(target) or set(start + target) - set("01"):
        raise ValueError("같은 길이의 이진 문자열을 넣으세요")
    wrong = [i for i, (x, y) in enumerate(zip(start, target)) if x != y]
    return -1 if len(wrong) % 2 else len(wrong) // 2


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
