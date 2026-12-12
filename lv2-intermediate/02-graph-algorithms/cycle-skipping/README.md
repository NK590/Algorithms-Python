---
level: 2
order: 9
tags: [cycle-skipping, graph-algorithms]
prerequisites: [functional-graph, simulation]
time: O(min(T+1,m))
space: O(min(T+1,m))
status: done
---

# 시뮬레이션 주기 건너뛰기

## 1. 언제 쓰나

같은 상태에서 다음 상태가 항상 같고 반복 횟수가 매우 큽니다.

선수 단원 · [Functional Graph (함수 그래프와 반복 합성)](../functional-graph/) · [Implementation and Simulation (구현·시뮬레이션)](../../../lv0-basics/05-implementation/simulation/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

현재 정수를 x라 하고 다음 값을 (ax+b) mod m으로 정합니다. 첫 방문 시각과 시각별 상태를 기록하다가 같은 x가 다시 나올 때 남은 시간을 주기로 나눕니다.

### 왜 이 방법이 맞는가

같은 상태에서 다음 값이 하나로 결정되므로 두 시점 이후의 수열도 귀납적으로 일치합니다. 반복 시작 이전의 꼬리를 제외한 주기 길이로만 나머지를 구해야 합니다.

### 작은 예제로 검산하기

함수의 입력은 `x, a, b, m, steps` 순서로 읽습니다. `solve(1, 2, 0, 6, 10)`에서 기대할 반환값은 `4`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

초기 1에서 두 배 후 법 6을 적용하면 1,2,4,2입니다. 시각 1부터 주기가 2이므로 시각 10은 시각 2와 같은 4입니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(x, a, b, m, steps)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[1,2,0,6,10]` → 출력 `4`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv2-intermediate/02-graph-algorithms/cycle-skipping/solution.py")
assert s.solve(1, 2, 0, 6, 10) == 4
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(min(T+1,m)), 공간은 O(min(T+1,m))입니다. 첫 상태도 0 이상 m 미만으로 정규화합니다. 사전 연산은 평균 상수로 봅니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 위치만 같으면 언제나 건너뛸 수 있을까요?</summary>

로봇이 같은 칸에서 다른 방향을 본다면 다음 칸이 달라집니다. 위치와 방향을 함께 정수 상태로 인코딩합니다.

</details>

## 7. 변형과 응용

격자가 작다면 각 칸의 켜짐을 정수 한 비트로 압축합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 메모리를 아끼려면 속도가 다른 두 포인터로 주기를 검출해 보세요.
