---
level: 4
order: 10
tags: [virtual-tree, tree-decomposition]
prerequisites: [lca, subtree-flattening]
time: 전처리 O(n log n), 질의 O(k log n)
space: O(n log n)와 질의당 O(k)
status: done
---

# 가상 트리와 거리 합

## 1. 언제 쓰나

큰 트리에서 선택한 k개 정점 쌍의 거리 합을 반복 질의합니다.

선수 단원 · [LCA (최소 공통 조상, Lowest Common Ancestor)](../../../lv3-advanced/03-graph-advanced/lca/) · [서브트리 평탄화 (Subtree Flattening)](../../../lv3-advanced/03-graph-advanced/subtree-flattening/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

부모 배열은 0번이 루트입니다. 선택한 정점을 DFS 진입 순으로 정렬합니다. 이웃한 쌍의 LCA를 보탠 뒤 다시 정렬하고 조상 스택으로 필요한 간선만 잇습니다.

### 왜 이 방법이 맞는가

분기가 필요한 정점의 서로 다른 자식 구간 경계에는 연속한 선택 정점 두 개가 존재합니다. 이들의 LCA가 바로 분기점입니다. 축약 간선 아래에 선택점 c개가 있으면 그 간선을 건너는 쌍은 c(k−c)개입니다.

### 작은 예제로 검산하기

함수의 입력은 `parent, queries` 순서로 읽습니다. `solve([-1, 0, 0, 1], [[2, 3], [0, 1, 3]])`에서 기대할 반환값은 `[3, 4]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

0의 자식 1,2와 1의 자식 3에서 2와 3을 고르면 LCA 0이 추가됩니다. 두 축약 길이는 1과 2이고 각각 한 쌍이 사용합니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(parent, queries)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[[-1,0,0,1],[[2,3],[0,1,3]]]` → 출력 `[3,4]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/02-tree-decomposition/virtual-tree/solution.py")
assert s.solve([-1, 0, 0, 1], [[2, 3], [0, 1, 3]]) == [3, 4]
```

## 5. 복잡도와 입력 크기 가이드

시간은 전처리 O(n log n), 질의 O(k log n), 공간은 O(n log n)와 질의당 O(k)입니다. 입력 중복 제거 비용은 원래 목록 길이에 비례합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 선택된 조상도 지울까요?</summary>

0과 1이 선택된 사슬에서는 0 자체도 끝점입니다. LCA로 추가된 점과 원래 선택점을 구별합니다.

</details>

## 7. 변형과 응용

가중 트리에서는 깊이 차이 대신 누적 거리를 사용합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 선택 정점을 잇는 최소 부분 트리의 길이도 계산하세요.
