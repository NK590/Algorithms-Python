import random

from pathlib import Path

from tools.loader import load_solution

hull = load_solution(Path(__file__).resolve().parents[3] /
                     "lv3-advanced/04-geometry/convex-hull/solution.py")
s = load_solution(__file__)


def check(points):
    faces = s.triangulate(points)
    boundary = hull.convex_hull(points)
    if len(boundary) < 3:
        assert not faces
        return
    area = 0
    used = set()
    for face in faces:
        a, b, c = [points[i] for i in face]
        assert s.orient(a, b, c) > 0
        area += s.orient(a, b, c)
        used.update(face)
        # 외심을 선형 방정식으로 독립적으로 계산한다. 분모를 곱해 정수로 비교.
        d = 2 * s.orient(a, b, c)
        e = sum(x*x for x in b) - sum(x*x for x in a)
        f = sum(x*x for x in c) - sum(x*x for x in a)
        x = e*(c[1]-a[1]) - f*(b[1]-a[1])
        y = f*(b[0]-a[0]) - e*(c[0]-a[0])
        radius = (x-d*a[0])**2 + (y-d*a[1])**2
        assert all((x-d*u)**2 + (y-d*v)**2 >= radius for u, v in points)
    assert used == {points.index(p) for p in points}
    assert area == abs(hull.polygon_area2(boundary))


def test_circles_and_coverage():
    rng = random.Random(17)
    for n in range(25):
        for _ in range(6):
            check([(rng.randrange(7), rng.randrange(7)) for _ in range(n)])
    check([(0, 0), (10**9, 1), (2*10**9 + 1, 2)])
    check([(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)])
    check([(i, -2*i) for i in range(20)])
