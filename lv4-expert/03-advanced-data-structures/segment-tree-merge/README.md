---
level: 4
order: 19
tags: [segment-tree-merge, advanced-data-structures]
prerequisites: [sparse-segment-tree, tree-dp]
time: O(n log(n+1))
space: O(n log(n+1))
status: done
---

# 동적 세그먼트 트리 병합

## 1. 언제 쓰나

서브트리의 가장 흔한 색과 빈도를 모두 구합니다.

선수 단원 · [희소 세그먼트 트리](../../../lv3-advanced/01-range-query-structures/sparse-segment-tree/) · [Tree DP (트리 DP)](../../../lv2-intermediate/03-trees/tree-dp/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

부모 배열은 0이 루트이고 parent[0]=−1입니다. 색을 압축하고 각 정점에 경로 하나짜리 트리를 만듭니다. 후위 순서로 자식의 트리를 부모 소유로 넘깁니다.

### 왜 이 방법이 맞는가

비어 있는 쪽에는 다른 트리 전체를 붙입니다. 둘 다 있으면 같은 값 구간끼리 재귀 병합하고 잎에서는 빈도를 합칩니다. 겹친 노드는 둘 중 하나가 사라지므로 재귀 비용을 최초 생성 노드 수에 청구할 수 있습니다.

### 작은 예제로 검산하기

함수의 입력은 `parent, colors` 순서로 읽습니다. `solve([-1, 0, 0], [2, 1, 1])`에서 기대할 반환값은 `[[1, 2], [1, 1], [1, 1]]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

루트 색 2, 자식 색 1과 1입니다. 첫 병합 후에는 1과 2가 동률이므로 작은 1이 이깁니다. 다음 병합 후 1이 두 번입니다. 정점마다 [색,빈도]를 기록합니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(parent, colors)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[[-1,0,0],[2,1,1]]` → 출력 `[[1,2],[1,1],[1,1]]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/03-advanced-data-structures/segment-tree-merge/solution.py")
assert s.solve([-1, 0, 0], [2, 1, 1]) == [[1, 2], [1, 1], [1, 1]]
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(n log(n+1)), 공간은 O(n log(n+1))입니다. 깊이는 압축된 색 수의 로그입니다. 파이썬 리스트 노드의 메모리도 고려합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 자식의 트리도 나중에 조회할 수 있을까요?</summary>

파괴적 병합은 노드를 공유하고 고칩니다. 필요한 답은 합치기 전에 복사해 둡니다.

</details>

## 7. 변형과 응용

자식끼리 교차하는 색 쌍 수는 잎에서 두 카운트를 곱해 구합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 동률인 색의 합을 저장하도록 결합을 바꾸세요.
