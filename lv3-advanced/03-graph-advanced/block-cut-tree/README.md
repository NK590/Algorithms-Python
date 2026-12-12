---
level: 3
order: 12
tags: [graph, bcc, lca]
prerequisites: [vertex-biconnected-components, lca]
time: 구축 O(V+E+T log T), 질의 O(log T)
space: O(V+E+T log T)
status: done
---

# 블록-단절점 트리와 정점 삭제 질의

## 1. 언제 쓰나 (문제 신호)

그래프가 고정되어 있고 매번 정점 x 하나를 가상으로 막았을 때 u와 v가 연결되는지 묻습니다. 각 질의가 끝나면 x는 다시 사용할 수 있습니다.

먼저 읽기 · [정점 이중 연결 요소](../vertex-biconnected-components/) · [LCA](../lca/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

원래 정점 V개에 각 블록을 나타내는 새 노드를 추가합니다. 한 블록 안의 서로 다른 정점과 블록 노드를 연결합니다. 단절점이 아닌 정점도 잎으로 유지해 원래 번호로 질의할 수 있습니다. 고립점은 혼자 트리 하나가 됩니다.

### 왜 이 방법이 맞는가

두 블록이 정점을 두 개 공유하거나 블록들이 원형으로 이어지면 연결점을 우회할 수 있어 분리된 최대 블록이라는 가정에 어긋납니다. 따라서 각 성분은 트리입니다. 하나의 블록은 끝점 이외의 정점 하나를 잃어도 두 끝점을 연결할 수 있습니다. 결국 원래 정점 x가 트리의 유일한 u–v 경로에 있을 때만 연결이 끊깁니다.

### 작은 예제로 검산하기

삼각형 0,1,2와 다리 1–3의 블록을 A,B라고 하면 0에서 3으로 가는 길은 0–A–1–B–3입니다. 2를 지워도 길이 남지만 1을 지우면 끊깁니다.

## 3. 손으로 따라가기

1. x가 끝점이거나 u와 v의 성분이 다르면 연결될 수 없습니다. u와 v가 같은 성분이고 x만 다른 성분이면 원래 연결을 유지합니다.
2. 같은 트리에서 `d(a,b) = depth[a]+depth[b]−2·depth[LCA(a,b)]`로 계산합니다.
3. 위 예시에서 d(0,3)=4입니다. x=1이면 2+2=4, x=2이면 2+4=6입니다. 트리에서 우회 거리는 가지를 왕복한 만큼 더 깁니다.

## 4. 구현

저장소 루트에서 `python tools/export_solution.py block-cut-tree > submit.py`를 실행하면 필요한 정의까지 한 파일로 묶입니다. 문제별 입출력은 아래 형식을 확인하세요.

`RemovalQueries`는 이진 점프 표를 한 번 만듭니다. 직접 실행은 N M Q, 0 기반 무방향 간선 M쌍, u v x 질의 Q개를 받아 1 또는 0을 출력합니다. 단일 파일에는 [blocks 함수](../vertex-biconnected-components/solution.py)도 포함하세요.

[참고 구현](solution.py) · [비교 테스트](test_solution.py)

저장소 최상위 폴더에서 실행하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv3-advanced/03-graph-advanced/block-cut-tree/solution.py")
t = s.RemovalQueries(4, [(0, 1), (1, 2), (2, 0), (1, 3)])
assert t.connected_without(0, 3, 2)
assert not t.connected_without(0, 3, 1)
```

## 5. 복잡도와 입력 크기 가이드

시간은 구축 O(V+E+T log T), 질의 O(log T), 공간은 O(V+E+T log T)입니다. T는 원래 정점 수와 블록 수의 합입니다. 질의 하나당 트리 거리 세 번이면 충분합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 0, 1, 2가 삼각형을 이룬다. 2와 0이 같은 블록이면 2를 지울 때 0과 1이 끊어질까?</summary>

0–1 간선이 남습니다. 블록 노드와 정점 노드를 구분하고 삭제 정점이 두 끝 사이의 트리 경로에 있는지 검사합니다.

</details>

삼각형에서 x가 같은 블록에 들어 있다는 사실만으로 막혔다고 하면 틀립니다. x의 원래 정점 노드가 경로 위에 있어야 합니다. x가 끝점이면 연결되지 않는다고 정의합니다.

## 7. 변형과 응용

트리에서 단절점 노드에만 1을 두고 경로 합을 구하면 두 지점 사이의 필수 통과 정점 수도 셀 수 있습니다.

## 8. 연습문제

[백준 세 문제와 단계별 힌트](problems.md)

## 9. 다음 단계

간선 하나를 제거하는 버전은 [다리 트리](../articulation-and-bridges/)로 바꾸어 풀어 보세요.
