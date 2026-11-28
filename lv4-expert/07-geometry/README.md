# 볼록 기하 (Convex Geometry)

축에 평행하지 않은 두 도형을 합성하거나, 평행이동한 도형끼리 닿는지 판정할 때는 **볼록 경계의 순서**를 활용할 수 있습니다.

| 문제에서 주어진 것 | 선택할 도구 | 얻는 결과 |
|---|---|---|
| 순서 없는 점 집합 | [볼록 껍질](../../lv3-advanced/04-geometry/convex-hull/) | 꼭짓점의 반시계 방향 순서 |
| 두 볼록 다각형 A, B에서 점을 하나씩 골라 더한 영역 | [민코프스키 합](minkowski-sum/) | A+B의 경계 |
| A를 움직여 B에 닿게 하는 모든 이동 벡터 | [민코프스키 합](minkowski-sum/) | B+(−A)의 내부와 경계 |
| 여러 직선이 허용하는 반평면들을 모두 만족하는 영역 | [반평면 교집합](../06-misc/half-plane-intersection/) | 공통 볼록 영역 |

[CCW와 외적](../../lv3-advanced/04-geometry/ccw/)에서 방향을 비교하는 법을 익히고, [볼록 껍질](../../lv3-advanced/04-geometry/convex-hull/)에서 좌표순과 경계 순서의 차이를 확인한 뒤 [민코프스키 합](minkowski-sum/)을 읽으세요.
