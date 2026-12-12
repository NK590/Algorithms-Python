---
level: 4
order: 9
tags: [dsu-on-tree, tree-decomposition]
prerequisites: [small-to-large, subtree-flattening]
time: 기대 O(n log(n+1))
space: O(n)
status: done
---

# DSU on Tree와 빈도 바구니

## 1. 언제 쓰나

모든 서브트리의 색 종류 수를 하나의 전역 빈도표로 구합니다.

선수 단원 · [작은 집합을 큰 집합에 병합하기 (Small-to-Large Merging)](../../../lv3-advanced/03-graph-advanced/small-to-large/) · [서브트리 평탄화 (Subtree Flattening)](../../../lv3-advanced/03-graph-advanced/subtree-flattening/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

0번 루트의 부모는 −1입니다. 각 정점에서 가장 큰 자식을 무거운 자식으로 정합니다. 가벼운 자식은 답만 남기고 표를 비우며 무거운 자식은 표를 유지합니다. 이후 가벼운 구간을 재삽입합니다.

### 왜 이 방법이 맞는가

무거운 자식 처리 직후에는 그 자식의 정점만 남습니다. 나머지 자식과 자신을 추가하면 정확한 서브트리가 됩니다. 가벼운 간선을 부모로 거슬러 오를 때마다 크기가 두 배 이상이므로 정점별 재삽입은 로그 번입니다.

### 작은 예제로 검산하기

함수의 입력은 `parent, colors` 순서로 읽습니다. `solve([-1, 0, 0, 1], [8, 8, 7, 9])`에서 기대할 반환값은 `[3, 2, 1, 1]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

루트의 자식이 1,2이고 1 아래 3이 있습니다. 2의 답을 저장하고 지운 뒤 1과 3을 유지합니다. 색 8,8,7,9에서 루트의 색은 7,8,9 세 종류입니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(parent, colors)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[[-1,0,0,1],[8,8,7,9]]` → 출력 `[3,2,1,1]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/02-tree-decomposition/dsu-on-tree/solution.py")
assert s.solve([-1, 0, 0, 1], [8, 8, 7, 9]) == [3, 2, 1, 1]
```

## 5. 복잡도와 입력 크기 가이드

시간은 기대 O(n log(n+1)), 공간은 O(n)입니다. 재귀 깊이를 피하려고 명시적 작업 스택을 사용합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 가벼운 자식의 정보를 지우지 않으면?</summary>

색이 다른 두 잎에서 두 번째 잎의 답에 첫 번째 색까지 섞입니다. keep 지시를 반환 때 확인합니다.

</details>

## 7. 변형과 응용

빈도별 색 개수를 추가하면 k번 이상 등장한 색 수도 구할 수 있습니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 각 자식마다 집합을 반환하는 구현과 최대 동시 저장량을 비교하세요.
