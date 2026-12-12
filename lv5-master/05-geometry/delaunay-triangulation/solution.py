"""정수 평면의 Bowyer–Watson 증분 삽입. 삼각형은 원본 인덱스의 반시계 순서."""
import sys


def orient(a, b, c):
    return (b[0]-a[0]) * (c[1]-a[1]) - (b[1]-a[1]) * (c[0]-a[0])


def incircle(a, b, c, d):
    """abc가 반시계일 때 d가 외접원 안에 있으면 양수."""
    ax, ay = a[0] - d[0], a[1] - d[1]
    bx, by = b[0] - d[0], b[1] - d[1]
    cx, cy = c[0] - d[0], c[1] - d[1]
    return ((ax*ax + ay*ay) * (bx*cy - by*cx)
            + (bx*bx + by*by) * (cx*ay - cy*ax)
            + (cx*cx + cy*cy) * (ax*by - ay*bx))


def triangulate(points):
    """중복점은 첫 번호로 통합하고 전부 공선이면 빈 목록을 반환한다."""
    p = list(points)
    n = len(p)
    if n < 3:
        return []
    if any(not isinstance(c, int) for xy in p for c in xy):
        raise ValueError("정수 좌표가 필요합니다")
    # 실제 세 점의 외접반지름은 abc/(4Δ) ≤ (3M)^3/2 이다.
    # 가상 꼭짓점을 모든 실제 외접원 바깥에 둔다.
    m = max(1, max(abs(c) for xy in p for c in xy))
    r = 64 * m**3
    p.extend([(-r, -r), (r, -r), (0, r)])
    triangles = [(n, n + 1, n + 2)]
    seen = set()
    for i in range(n):
        point = tuple(p[i])
        if point in seen:
            continue
        seen.add(point)
        keep = []
        boundary = set()
        for a, b, c in triangles:
            if incircle(p[a], p[b], p[c], point) <= 0:
                keep.append((a, b, c))
                continue
            for u, v in ((a, b), (b, c), (c, a)):
                if (v, u) in boundary:
                    boundary.remove((v, u))
                else:
                    boundary.add((u, v))
        for u, v in boundary:
            if orient(p[u], p[v], point) > 0:
                keep.append((u, v, i))
        triangles = keep
    return [t for t in triangles if max(t) < n]


if __name__ == "__main__":
    read = sys.stdin.readline
    faces = triangulate([tuple(map(int, read().split())) for _ in range(int(read()))])
    print(len(faces))
    for face in faces:
        print(*face)
