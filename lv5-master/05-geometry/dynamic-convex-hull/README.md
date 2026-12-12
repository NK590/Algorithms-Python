---
level: 5
order: 3
tags: [dynamic-convex-hull, geometry]
prerequisites: [convex-hull, sqrt-decomposition]
time: 준비 O(Q log Q), 갱신 O(√Q), 질의 O(√Q log Q)
space: O(Q)
status: done
---

# 삽입·삭제가 있는 동적 볼록 껍질

## 1. 언제 쓰나

점들이 들어오고 나갈 때 방향마다 내적의 최댓값을 구합니다.

선수 단원 · [Convex Hull (볼록 껍질)](../../../lv3-advanced/04-geometry/convex-hull/) · [제곱근 분할 (Sqrt Decomposition)](../../../lv3-advanced/06-query-techniques/sqrt-decomposition/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

연산은 [add,x,y], [del,x,y], [max,a,b]입니다. 등장할 좌표를 미리 정렬해 블록으로 나눕니다. 블록별 위·아래 볼록 사슬을 유지하고 한 점이 바뀌면 해당 블록만 재구성합니다.

### 왜 이 방법이 맞는가

목적식 ax+by에서 b가 양수이면 위쪽, 음수이면 아래쪽 경계에 최대가 있습니다. x 증가 순서로 해당 사슬에서 목적값은 증가 후 감소하므로 이웃 값을 비교해 정점을 찾습니다. 각 블록의 최대 중 최대가 전체 답입니다.

### 작은 예제로 검산하기

함수의 입력은 `ops` 순서로 읽습니다. `solve([['add', 0, 0], ['add', 2, 1], ['max', 1, 1], ['del', 2, 1], ['max', 1, 1]])`에서 기대할 반환값은 `[3, 0]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

(0,0)과 (2,1)에서 (1,1) 방향의 지지값은 3입니다. 뒤의 점을 지우면 0입니다. 같은 점을 중복 삽입하면 개수가 0이 될 때까지 유효합니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(ops)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[[["add",0,0],["add",2,1],["max",1,1],["del",2,1],["max",1,1]]]` → 출력 `[3,0]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv5-master/05-geometry/dynamic-convex-hull/solution.py")
assert s.solve([['add', 0, 0], ['add', 2, 1], ['max', 1, 1], ['del', 2, 1], ['max', 1, 1]]) == [3, 0]
```

## 5. 복잡도와 입력 크기 가이드

시간은 준비 O(Q log Q), 갱신 O(√Q), 질의 O(√Q log Q), 공간은 O(Q)입니다. 좌표 후보는 오프라인으로 수집하고 답은 연산 순서대로 냅니다. 빈 집합의 질의는 null입니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 같은 x의 모든 점을 위쪽 사슬에 두면?</summary>

끝의 수직 변에서 단봉성 판단을 흐릴 수 있습니다. 위에는 가장 큰 y, 아래에는 가장 작은 y만 남깁니다.

</details>

## 7. 변형과 응용

최솟값은 방향을 뒤집어 최댓값의 부호를 바꿉니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 삽입만 있을 때 같은 크기 블록을 합치는 방법과 비교하세요.
