"""정수 좌표 볼록 경계 두 개의 민코프스키 합. 직접 실행은 백준 2244 형식."""
import sys

Point = tuple[int, int]


def _cross(a: Point, b: Point, c: Point) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _boundary(vertices: list[Point]) -> list[Point]:
    """볼록 경계의 중간 공선점을 빼고, 가장 아래·왼쪽 꼭짓점에서 반시계로 시작한다."""
    points = []
    for point in vertices:
        if not points or point != points[-1]:
            points.append(point)
    if len(points) > 1 and points[0] == points[-1]:
        points.pop()
    if len(points) < 2:
        return points

    n = len(points)
    area2 = sum(points[i - 1][0] * points[i][1] - points[i - 1][1] * points[i][0]
                for i in range(n))
    if area2 == 0:
        if any(_cross(points[0], points[1], p) for p in points[2:]):
            raise ValueError("볼록 경계 순서로 입력하세요")
        points = [min(points), max(points)]
    else:
        if area2 < 0:
            points.reverse()
        corners = []
        for i, point in enumerate(points):
            turn = _cross(points[i - 1], point, points[(i + 1) % n])
            if turn < 0:
                raise ValueError("볼록 다각형이 필요합니다")
            if turn > 0:
                corners.append(point)
        points = corners

    start = min(range(len(points)), key=lambda i: (points[i][1], points[i][0]))
    return points[start:] + points[:start]


def _edges(points: list[Point]) -> list[Point]:
    if len(points) == 1:
        return []
    edges = []
    for i, (x, y) in enumerate(points):
        next_x, next_y = points[(i + 1) % len(points)]
        edges.append((next_x - x, next_y - y))
    return edges


def _compare_angle(a: Point, b: Point) -> int:
    """+x축에서 반시계로 잰 방향각을 비교한다. 두 벡터는 0이 아니다."""
    lower_a = a[1] < 0 or (a[1] == 0 and a[0] < 0)
    lower_b = b[1] < 0 or (b[1] == 0 and b[0] < 0)
    if lower_a != lower_b:
        return 1 if lower_a else -1
    cross = a[0] * b[1] - a[1] * b[0]
    if cross > 0:
        return -1
    if cross < 0:
        return 1
    return 0


def minkowski_sum(a: list[Point], b: list[Point]) -> list[Point]:
    """볼록 경계의 합을 (x, y)가 최소인 점부터 반시계로 반환한다. 빈 집합·점·선분 지원."""
    a = _boundary(a)
    b = _boundary(b)
    if not a or not b:
        return []
    left, right = _edges(a), _edges(b)
    i = j = 0
    x, y = a[0][0] + b[0][0], a[0][1] + b[0][1]
    result = [(x, y)]
    while i < len(left) or j < len(right):
        if i == len(left):
            direction = 1
        elif j == len(right):
            direction = -1
        else:
            direction = _compare_angle(left[i], right[j])
        if direction <= 0:
            dx, dy = left[i]
            x += dx
            y += dy
            i += 1
        if direction >= 0:
            dx, dy = right[j]
            x += dx
            y += dy
            j += 1
        if (x, y) != result[0]:
            result.append((x, y))

    first = min(range(len(result)), key=result.__getitem__)
    return result[first:] + result[:first]


def main() -> None:
    read = sys.stdin.readline
    n, m = map(int, read().split())
    a = [tuple(map(int, read().split())) for _ in range(n)]
    b = [tuple(map(int, read().split())) for _ in range(m)]
    result = minkowski_sum(a, b)
    print(len(result))
    for x, y in result:
        print(x, y)


if __name__ == "__main__":
    main()
