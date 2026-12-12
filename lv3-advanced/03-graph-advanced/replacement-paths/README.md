---
level: 3
order: 14
tags: [replacement-paths, graph-advanced]
prerequisites: [dijkstra, path-reconstruction]
time: O(V(V+E) log(E+2))
space: O(V+E)
status: done
---

# 간선 차단과 대체 경로

## 1. 언제 쓰나

도로 하나를 막았을 때 최단 거리의 최대 증가량을 구합니다.

선수 단원 · [Dijkstra's Algorithm (다익스트라 알고리즘)](../../../lv2-intermediate/01-shortest-path/dijkstra/) · [최단 경로와 선택 복원](../../../lv1-elementary/05-graph-basics/path-reconstruction/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

길이가 음수가 아닌 도로를 가정합니다. 0에서 V−1까지 양방향 양수 간선의 최단 경로 하나를 간선 번호로 복원합니다. 그 위의 간선만 하나씩 제외해 다시 탐색하고 단절이면 −1을 돌려줍니다.

### 왜 이 방법이 맞는가

선택한 최단 경로 밖의 간선을 없애도 그 경로 자체는 남습니다. 간선을 제거해 비용이 줄 수 없으므로 그 경우 증가량은 0입니다. 동률 최단 경로가 더 있어도 같은 논리가 적용됩니다.

### 작은 예제로 검산하기

함수의 입력은 `n, edges` 순서로 읽습니다. `solve(3, [[0, 1, 1], [1, 2, 1], [0, 2, 5]])`에서 기대할 반환값은 `3`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

비용 1씩 두 번 가는 경로와 비용 5의 직통이 있습니다. 원래 2에서 한 간선을 막으면 5가 되어 지연은 3입니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(n, edges)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[3,[[0,1,1],[1,2,1],[0,2,5]]]` → 출력 `3`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv3-advanced/03-graph-advanced/replacement-paths/solution.py")
assert s.solve(3, [[0, 1, 1], [1, 2, 1], [0, 2, 5]]) == 3
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(V(V+E) log(E+2)), 공간은 O(V+E)입니다. 최대 V−1번 다시 계산하므로 작은 그래프부터 적용합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 정점 두 개로 차단 간선을 구분하면?</summary>

비용 1과 3인 평행 도로 중 하나를 막아도 다른 도로는 남습니다. 입력 번호로 건너뜁니다.

</details>

## 7. 변형과 응용

두 경로가 공유하는 필수 간선을 찾는 판정에도 쓸 수 있습니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 최악의 간선 번호까지 반환하게 바꾸세요.
