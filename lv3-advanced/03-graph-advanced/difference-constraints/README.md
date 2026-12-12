---
level: 3
order: 15
tags: [difference-constraints, graph-advanced]
prerequisites: [bellman-ford]
time: O(VE+V)
space: O(V)
status: done
---

# 차분 제약 시스템

## 1. 언제 쓰나

두 변수의 차이에 대한 상한과 하한이 동시에 주어집니다.

선수 단원 · [Bellman-Ford Algorithm (벨만-포드 알고리즘)](../../../lv2-intermediate/01-shortest-path/bellman-ford/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

[u,v,c]는 x[v]−x[u]≤c입니다. u에서 v로 비용 c인 간선을 만듭니다. 모든 변수를 0으로 시작해 각 간선이 요구하는 상한까지 값을 낮춥니다.

### 왜 이 방법이 맞는가

사이클의 식을 더하면 왼쪽은 0입니다. 음수 사이클은 모순입니다. 반대로 음수 사이클이 없으면 가상 출발점에서 모든 정점으로 0 간선을 붙인 최단 거리가 삼각 부등식으로 모든 식을 만족합니다.

### 작은 예제로 검산하기

함수의 입력은 `n, constraints` 순서로 읽습니다. `solve(2, [[0, 1, -2], [1, 0, 3]])`에서 기대할 반환값은 `[0, -2]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

x1−x0≤−2이면 x1을 −2로 낮춥니다. x0−x1≤3이면 2≤3이라 그대로 끝납니다. 전체를 같은 양만큼 이동해도 해입니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(n, constraints)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[2,[[0,1,-2],[1,0,3]]]` → 출력 `[0,-2]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv3-advanced/03-graph-advanced/difference-constraints/solution.py")
assert s.solve(2, [[0, 1, -2], [1, 0, 3]]) == [0, -2]
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(VE+V), 공간은 O(V)입니다. 간선 배열 외에는 거리만 필요합니다. V번째에도 완화되면 해가 없습니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 하한 x1−x0≥3을 그대로 간선으로 넣으면?</summary>

부호와 방향을 함께 바꿔 x0−x1≤−3으로 기록해야 합니다. 음수 사이클이 있으면 null을 반환합니다.

</details>

## 7. 변형과 응용

정수의 엄격 부등식은 경계를 1만큼 옮겨 비엄격식으로 변환합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 등식을 서로 반대인 두 간선으로 표현하세요.
