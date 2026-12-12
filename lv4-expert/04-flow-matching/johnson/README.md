---
level: 4
order: 18
tags: [johnson, flow-matching]
prerequisites: [bellman-ford, dijkstra]
time: O(V(V+E) log(E+2))
space: O(V²+E)
status: done
---

# 존슨 알고리즘

## 1. 언제 쓰나

음수 간선이 있는 희소 방향 그래프에서 모든 쌍의 거리를 구합니다.

선수 단원 · [Bellman-Ford Algorithm (벨만-포드 알고리즘)](../../../lv2-intermediate/01-shortest-path/bellman-ford/) · [Dijkstra's Algorithm (다익스트라 알고리즘)](../../../lv2-intermediate/01-shortest-path/dijkstra/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

가상 출발점에서 비용 0으로 전 정점에 연결한 뒤 벨만–포드로 잠재값 h를 구합니다. 각 간선 비용을 w+h[u]−h[v]로 바꿔 매 정점에서 다익스트라를 실행합니다.

### 왜 이 방법이 맞는가

h[v]≤h[u]+w라 새 비용은 음수가 아닙니다. 경로를 따라 내부 잠재값이 지워져 양 끝점 차이만 남으므로 최단 경로의 순서는 유지됩니다. 음수 사이클은 전체 null, 미도달은 행렬 원소 null입니다.

### 작은 예제로 검산하기

함수의 입력은 `n, edges` 순서로 읽습니다. `solve(3, [[0, 1, -2], [1, 2, 3]])`에서 기대할 반환값은 `[[0, -2, 1], [None, 0, 3], [None, None, 0]]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

0→1이 −2, 1→2가 3이면 h는 [0,−2,0]입니다. 새 비용은 0,1이므로 0에서 2까지 1이고 원래 거리도 1입니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(n, edges)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[3,[[0,1,-2],[1,2,3]]]` → 출력 `[[0,-2,1],[null,0,3],[null,null,0]]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/04-flow-matching/johnson/solution.py")
assert s.solve(3, [[0, 1, -2], [1, 2, 3]]) == [[0, -2, 1], [None, 0, 3], [None, None, 0]]
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(V(V+E) log(E+2)), 공간은 O(V²+E)입니다. 조밀하면 삼중 반복문 풀이와 비교합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 한 출발점에서만 잠재값을 계산하면?</summary>

다른 성분의 음수 사이클과 간선을 놓칩니다. 모든 h를 처음에 0으로 둡니다.

</details>

## 7. 변형과 응용

거리의 한 행만 필요하면 순차적으로 내보냅니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 음수 간선이 없을 때 h의 값을 설명하세요.
