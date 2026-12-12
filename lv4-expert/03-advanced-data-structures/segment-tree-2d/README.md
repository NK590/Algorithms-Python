---
level: 4
order: 17
tags: [data-structure, segment-tree, grid]
prerequisites: [segment-tree, two-dimensional-prefix-sum]
time: 구축 O(HW), 연산 O(log(H+1)·log(W+1))
space: O(HW)
status: done
---

# 2차원 세그먼트 트리

## 1. 언제 쓰나 (문제 신호)

격자의 한 칸을 새 값으로 바꾸는 연산과 직사각형 합 질의가 섞입니다. 모든 갱신을 마친 뒤에야 조회한다면 차분 배열과 누적 합을 먼저 검토하세요.

먼저 읽기 · [Segment Tree](../../../lv3-advanced/01-range-query-structures/segment-tree/) · [Two-dimensional Prefix Sum](../../../lv1-elementary/04-range-techniques/two-dimensional-prefix-sum/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

행 트리의 각 노드에 열 트리를 둡니다. `tree[i][j]`는 행 노드 i가 담당하는 행 집합과 열 노드 j가 담당하는 열 집합의 곱에 든 값의 합입니다. 먼저 실제 행마다 열 트리를 채우고 두 자식 행의 같은 열 노드끼리 더합니다.

### 왜 이 방법이 맞는가

행 범위를 서로 겹치지 않는 노드들로 분해한 뒤, 선택한 각 노드에서 열 범위도 겹치지 않게 분해합니다. 따라서 직사각형의 각 칸은 정확히 한 번 포함됩니다. 한 칸을 바꾸면 그 칸의 행 조상과 열 조상의 모든 조합에 같은 차이를 더하면 됩니다.

### 작은 예제로 검산하기

두 행이 [1,2,3], [4,5,6]인 표에서 열 1,2의 합은 16입니다. 5를 −1로 대입하면 차이는 −6이고 같은 질의의 답은 10입니다.

## 3. 손으로 따라가기

H=2, W=3에서 잎 위치는 행 번호에 2, 열 번호에 3을 더합니다.

- (1,1)은 (3,4)에 있습니다. 행 경로는 3→1, 열 경로는 4→2→1입니다.
- 2×3=6개 노드 쌍에 −6을 더합니다. 그중 (1,2)는 두 행의 열 1과 2를 모두 포함합니다.
- 같은 칸에 −1을 다시 쓰면 변화량은 0입니다. 전체 합도 15로 유지됩니다.

## 4. 구현

`assign`은 점 대입, `query`는 위·왼쪽 포함, 아래·오른쪽 제외입니다. 직접 실행은 백준 11658의 1 기반 양 끝 포함 입력을 받습니다. 왼쪽 위의 두 좌표만 1씩 줄입니다.

[참고 구현](solution.py) · [비교 테스트](test_solution.py)

저장소 최상위 폴더에서 실행하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/03-advanced-data-structures/segment-tree-2d/solution.py")
t = s.SegmentTree2D([[1, 2, 3], [4, 5, 6]])
assert t.query(0, 1, 2, 3) == 16
t.assign(1, 1, -1)
assert t.query(0, 1, 2, 3) == 10
```

## 5. 복잡도와 입력 크기 가이드

시간은 구축 O(HW), 연산 O(log(H+1)·log(W+1)), 공간은 O(HW)입니다. 트리의 참조 칸만 4HW개입니다. 파이썬 정수와 행 리스트 비용도 있으므로 좌표가 크고 점이 적다면 오프라인 스위프나 희소 구조를 검토하세요.

## 6. 자주 하는 실수

5를 −1로 바꿀 때 −1을 누적하면 4가 됩니다. 대입 이전 값과 차이를 구하세요. `min`으로 바꾸는 경우 차이 갱신 대신 두 자식에서 부모를 다시 계산해야 합니다.

## 7. 변형과 응용

합만 필요하면 2차원 펜윅 트리로 메모리를 줄일 수 있습니다. 최댓값처럼 역연산이 없는 집계에 이 구조를 응용해 보세요.

## 8. 연습문제

[백준 세 문제와 단계별 힌트](problems.md)

## 9. 다음 단계

[직사각형 합집합](../../../lv3-advanced/04-geometry/rectangle-union-sweep/)에서 한 차원을 사건 순서로 없애는 이유를 비교하세요.
