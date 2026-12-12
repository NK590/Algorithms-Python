# Platinum 도전 · 20주

[모든 경로](README.md) · 주당 10시간 기준 · 선수 경험은 구현, 정렬과 순열 생성 경험

각 주의 두 단원과 연결된 두 문제를 순서대로 풉니다. 복습은 이전 풀이를 닫고 진행하세요. 체크 표시는 개인 사본에서 바꿀 수 있습니다. 매주 틀린 입력 한 개와 수정 이유를 남기세요.

## 1~4주 · 코딩 테스트의 기본 도구

- [ ] **1주차** · 동점 정렬 규칙과 중복 제거 조건을 말한다.
  - [Sorting in Practice (정렬 활용)](../../lv1-elementary/02-sorting/sort-with-key/) → [1181 단어 정렬](https://acmicpc.net/problem/1181)
  - [Set and Dict (집합과 딕셔너리 활용)](../../lv1-elementary/01-data-structures/set-and-dict/) → [25192 인사성 밝은 곰곰이](https://acmicpc.net/problem/25192)
  - 복습 · 오늘 푼 첫 문제를 하루 뒤에 다시 풉니다.
- [ ] **2주차** · 같은 명령열을 스택과 큐에 넣고 상태를 비교한다.
  - [Stack (스택)](../../lv1-elementary/01-data-structures/stack/) → [3986 좋은 단어](https://acmicpc.net/problem/3986)
  - [Queue (큐)](../../lv1-elementary/01-data-structures/queue/) → [2164 카드2](https://acmicpc.net/problem/2164)
  - 복습 · 1주차 25192번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **3주차** · 반복해서 더한 구간과 제거한 구간을 표시한다.
  - [Prefix Sum (누적 합)](../../lv1-elementary/04-range-techniques/prefix-sum/) → [11659 구간 합 구하기 4](https://acmicpc.net/problem/11659)
  - [Two Pointers (투 포인터)](../../lv1-elementary/04-range-techniques/two-pointers/) → [2470 두 용액](https://acmicpc.net/problem/2470)
  - 복습 · 2주차 2164번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **4주차** · 판정이 바뀌는 두 경계값을 모두 시험한다.
  - [Binary Search (이분 탐색)](../../lv1-elementary/03-binary-search/binary-search/) → [1920 수 찾기](https://acmicpc.net/problem/1920)
  - [Parametric Search (매개변수 탐색)](../../lv2-intermediate/08-search-techniques/parametric-search/) → [1654 랜선 자르기](https://acmicpc.net/problem/1654)
  - 복습 · 3주차 2470번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 같은 입력을 두 자료구조로 처리하고 연산 비용을 비교한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 5~8주 · 탐색과 최적화 입문

- [ ] **5주차** · 한 정점에서 출발해 방문 순서와 복귀 순서를 적는다.
  - [Graph (그래프)](../../lv1-elementary/05-graph-basics/graph/) → [1260 DFS와 BFS](https://acmicpc.net/problem/1260)
  - [DFS (Depth-First Search, 깊이 우선 탐색)](../../lv1-elementary/05-graph-basics/dfs/) → [2606 바이러스](https://acmicpc.net/problem/2606)
  - 복습 · 1주차 25192번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **6주차** · 칸을 정점으로 바꾸어 거리 층을 그린다.
  - [BFS (Breadth-First Search, 너비 우선 탐색)](../../lv1-elementary/05-graph-basics/bfs/) → [24444 알고리즘 수업 - 너비 우선 탐색 1](https://acmicpc.net/problem/24444)
  - [Grid Search (격자 탐색)](../../lv1-elementary/05-graph-basics/grid-search/) → [2178 미로 탐색](https://acmicpc.net/problem/2178)
  - 복습 · 2주차 2164번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **7주차** · 중복 선택이 처음 생기는 깊이를 찾아 막는다.
  - [Permutations and Combinations (순열과 조합 나열)](../../lv0-basics/03-brute-force/permutations-and-combinations/) → [15650 N과 M (2)](https://acmicpc.net/problem/15650)
  - [Backtracking (백트래킹)](../../lv1-elementary/07-algorithm-paradigms/backtracking/) → [15649 N과 M (1)](https://acmicpc.net/problem/15649)
  - 복습 · 3주차 2470번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **8주차** · 현재 최선만 택하면 틀리는 입력을 하나 만든다.
  - [Greedy Algorithm (그리디 알고리즘, 탐욕적 기법)](../../lv1-elementary/07-algorithm-paradigms/greedy/) → [5585 거스름돈](https://acmicpc.net/problem/5585)
  - [Dynamic Programming (다이나믹 프로그래밍, 동적 계획법)](../../lv1-elementary/07-algorithm-paradigms/dynamic-programming/) → [11726 2×n 타일링](https://acmicpc.net/problem/11726)
  - 복습 · 4주차 1654번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 탐색 순서와 방문 표시 시점을 코드 없이 설명한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 9~12주 · 그래프와 수열의 상태

- [ ] **9주차** · 사이클을 만들지 않는 간선 선택을 증명한다.
  - [Union-Find (유니온 파인드, Disjoint Set - 서로소 집합)](../../lv2-intermediate/02-graph-algorithms/union-find/) → [1976 여행 가자](https://acmicpc.net/problem/1976)
  - [Kruskal's Algorithm (크루스칼 알고리즘, 최소 스패닝 트리)](../../lv2-intermediate/02-graph-algorithms/kruskal/) → [1197 최소 스패닝 트리](https://acmicpc.net/problem/1197)
  - 복습 · 5주차 2606번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **10주차** · 힙에서 오래된 거리 후보를 버리는 이유를 설명한다.
  - [Priority Queue (우선순위 큐)와 힙](../../lv1-elementary/01-data-structures/priority-queue/) → [2075 N번째 큰 수](https://acmicpc.net/problem/2075)
  - [Dijkstra's Algorithm (다익스트라 알고리즘)](../../lv2-intermediate/01-shortest-path/dijkstra/) → [1238 파티](https://acmicpc.net/problem/1238)
  - 복습 · 6주차 2178번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **11주차** · 의존 관계가 있는 점화식의 계산 순서를 정한다.
  - [Topological Sort (위상 정렬)](../../lv2-intermediate/02-graph-algorithms/topological-sort/) → [2623 음악프로그램](https://acmicpc.net/problem/2623)
  - [DP Practice (1차원·2차원 DP 연습)](../../lv1-elementary/07-algorithm-paradigms/dp-practice/) → [1932 정수 삼각형](https://acmicpc.net/problem/1932)
  - 복습 · 7주차 15649번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **12주차** · 물건의 중복 사용과 같은 값의 중복 선택을 막는다.
  - [Knapsack Problem (배낭 문제)](../../lv2-intermediate/04-dynamic-programming/knapsack/) → [12865 평범한 배낭](https://acmicpc.net/problem/12865)
  - [LIS (가장 긴 증가하는 부분 수열)](../../lv2-intermediate/04-dynamic-programming/lis/) → [12015 가장 긴 증가하는 부분 수열 2](https://acmicpc.net/problem/12015)
  - 복습 · 8주차 11726번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 새 문제에서 정점과 간선 또는 DP 상태를 10분 안에 정한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 13~16주 · 트리와 구간

- [ ] **13주차** · 부모와 자식의 계산 순서를 구분한다.
  - [Tree (트리)](../../lv1-elementary/05-graph-basics/tree/) → [1068 트리](https://acmicpc.net/problem/1068)
  - [Tree Traversal (트리 순회)](../../lv1-elementary/05-graph-basics/tree-traversal/) → [9934 완전 이진 트리](https://acmicpc.net/problem/9934)
  - 복습 · 9주차 1197번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **14주차** · 서브트리 둘을 잇는 최적 경로를 그린다.
  - [Tree Diameter (트리의 지름)](../../lv2-intermediate/03-trees/tree-diameter/) → [1967 트리의 지름](https://acmicpc.net/problem/1967)
  - [Tree DP (트리 DP)](../../lv2-intermediate/03-trees/tree-dp/) → [2533 사회망 서비스(SNS)](https://acmicpc.net/problem/2533)
  - 복습 · 10주차 1238번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **15주차** · 구간 합과 구간 최솟값의 갱신 차이를 설명한다.
  - [Fenwick Tree (펜윅 트리, Binary Indexed Tree)](../../lv3-advanced/01-range-query-structures/fenwick-tree/) → [2042 구간 합 구하기](https://acmicpc.net/problem/2042)
  - [Segment Tree (세그먼트 트리, 구간 트리)](../../lv3-advanced/01-range-query-structures/segment-tree/) → [2357 최솟값과 최댓값](https://acmicpc.net/problem/2357)
  - 복습 · 11주차 1932번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **16주차** · 서브트리 구간과 두 정점의 공통 조상을 손으로 찾는다.
  - [서브트리 평탄화 (Subtree Flattening)](../../lv3-advanced/03-graph-advanced/subtree-flattening/) → [14268 회사 문화 2](https://acmicpc.net/problem/14268)
  - [LCA (최소 공통 조상, Lowest Common Ancestor)](../../lv3-advanced/03-graph-advanced/lca/) → [11438 LCA 2](https://acmicpc.net/problem/11438)
  - 복습 · 12주차 12015번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 배열 위치, 원래 정점 번호와 트리 노드 번호를 구별한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 17~20주 · 응용 그래프와 문자열

- [ ] **17주차** · 추가 정보가 필요한 경우와 가중치가 다른 경우를 구분한다.
  - [State-Space BFS (상태 공간 BFS)](../../lv2-intermediate/01-shortest-path/state-space-bfs/) → [1600 말이 되고픈 원숭이](https://acmicpc.net/problem/1600)
  - [0-1 BFS (0-1 너비 우선 탐색)](../../lv2-intermediate/01-shortest-path/zero-one-bfs/) → [13549 숨바꼭질 3](https://acmicpc.net/problem/13549)
  - 복습 · 13주차 9934번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **18주차** · 음수 사이클 영향과 도달 불가를 분리한다.
  - [Bellman-Ford Algorithm (벨만-포드 알고리즘)](../../lv2-intermediate/01-shortest-path/bellman-ford/) → [1865 웜홀](https://acmicpc.net/problem/1865)
  - [Floyd-Warshall Algorithm (플로이드-워셜 알고리즘)](../../lv2-intermediate/01-shortest-path/floyd-warshall/) → [11404 플로이드](https://acmicpc.net/problem/11404)
  - 복습 · 14주차 2533번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **19주차** · 한 절을 두 함의로 바꾸고 모순 조건을 확인한다.
  - [SCC (강한 연결 요소, Strongly Connected Components)](../../lv3-advanced/03-graph-advanced/scc/) → [4196 도미노](https://acmicpc.net/problem/4196)
  - [2-SAT](../../lv3-advanced/03-graph-advanced/two-sat/) → [11280 2-SAT - 3](https://acmicpc.net/problem/11280)
  - 복습 · 15주차 2357번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **20주차** · 접두사 상태를 하나의 패턴과 여러 패턴에서 비교한다.
  - [KMP Algorithm (KMP 알고리즘)](../../lv2-intermediate/07-strings/kmp/) → [1786 찾기](https://acmicpc.net/problem/1786)
  - [Trie (트라이, 접두사 트리)](../../lv2-intermediate/07-strings/trie/) → [14725 개미굴](https://acmicpc.net/problem/14725)
  - 복습 · 16주차 11438번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 낯선 문제에 같은 알고리즘을 적용할 수 있는 전제와 반례를 설명한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 최종 점검

- [ ] [실전 모의 대회 제3회](../mock-contests.md#제3회)를 제한 시간 안에 치르고, 이미 푼 세트라면 [기출 종합 평가](../contest-review.md)를 사용합니다.
- [ ] 실패 유형을 모델링, 증명, 구현, 시간 관리로 나누어 적습니다.
- [ ] 일주일 뒤 미해결 문제를 다시 풀거나, 전부 풀었다면 가장 오래 걸린 문제의 다른 풀이를 검산합니다.
