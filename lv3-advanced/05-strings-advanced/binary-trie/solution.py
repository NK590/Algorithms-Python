"""삭제 가능한 이진 트라이. 직접 실행은 JSON 인자 배열 한 줄을 읽는다."""


def solve(ops):
    bits = max((x.bit_length() for _, x in ops), default=0) or 1
    nodes = [[-1, -1, 0]]
    ans = []
    for op, x in ops:
        if x < 0 or op not in ("+", "-", "?"):
            raise ValueError("잘못된 명령")
        u = score = 0
        path = [0]
        if op == "?" and not nodes[0][2]:
            raise ValueError("빈 집합")
        for i in reversed(range(bits)):
            b = (x >> i) & 1
            v = nodes[u][1 - b]
            if op == "?" and v >= 0 and nodes[v][2]:
                b ^= 1
                score |= 1 << i
            if nodes[u][b] < 0:
                if op != "+":
                    raise ValueError("없는 값")
                nodes[u][b] = len(nodes)
                nodes.append([-1, -1, 0])
            u = nodes[u][b]
            path.append(u)
        if op == "?":
            ans.append(score)
        else:
            if op == "-" and not nodes[u][2]:
                raise ValueError("없는 값")
            for v in path:
                nodes[v][2] += 1 if op == "+" else -1
    return ans


if __name__ == "__main__":
    import json

    print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))
