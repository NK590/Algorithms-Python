# ICPC 대비 · 32주

[모든 경로](README.md) · 주당 14시간 기준 · 선수 경험은 그래프 순회, 정렬, 기본 자료구조

각 주의 두 단원과 연결된 두 문제를 순서대로 풉니다. 복습은 이전 풀이를 닫고 진행하세요. 체크 표시는 개인 사본에서 바꿀 수 있습니다. 매주 틀린 입력 한 개와 수정 이유를 남기세요.

## 1~4주 · 탐색과 최적화 입문

- [ ] **1주차** · 한 정점에서 출발해 방문 순서와 복귀 순서를 적는다.
  - [Graph (그래프)](../../lv1-elementary/05-graph-basics/graph/) → [1260 DFS와 BFS](https://acmicpc.net/problem/1260)
  - [DFS (Depth-First Search, 깊이 우선 탐색)](../../lv1-elementary/05-graph-basics/dfs/) → [2606 바이러스](https://acmicpc.net/problem/2606)
  - 복습 · 오늘 푼 첫 문제를 하루 뒤에 다시 풉니다.
- [ ] **2주차** · 칸을 정점으로 바꾸어 거리 층을 그린다.
  - [BFS (Breadth-First Search, 너비 우선 탐색)](../../lv1-elementary/05-graph-basics/bfs/) → [24444 알고리즘 수업 - 너비 우선 탐색 1](https://acmicpc.net/problem/24444)
  - [Grid Search (격자 탐색)](../../lv1-elementary/05-graph-basics/grid-search/) → [2178 미로 탐색](https://acmicpc.net/problem/2178)
  - 복습 · 1주차 2606번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **3주차** · 중복 선택이 처음 생기는 깊이를 찾아 막는다.
  - [Permutations and Combinations (순열과 조합 나열)](../../lv0-basics/03-brute-force/permutations-and-combinations/) → [15650 N과 M (2)](https://acmicpc.net/problem/15650)
  - [Backtracking (백트래킹)](../../lv1-elementary/07-algorithm-paradigms/backtracking/) → [15649 N과 M (1)](https://acmicpc.net/problem/15649)
  - 복습 · 2주차 2178번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **4주차** · 현재 최선만 택하면 틀리는 입력을 하나 만든다.
  - [Greedy Algorithm (그리디 알고리즘, 탐욕적 기법)](../../lv1-elementary/07-algorithm-paradigms/greedy/) → [5585 거스름돈](https://acmicpc.net/problem/5585)
  - [Dynamic Programming (다이나믹 프로그래밍, 동적 계획법)](../../lv1-elementary/07-algorithm-paradigms/dynamic-programming/) → [11726 2×n 타일링](https://acmicpc.net/problem/11726)
  - 복습 · 3주차 15649번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 탐색 순서와 방문 표시 시점을 코드 없이 설명한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 5~8주 · 그래프와 수열의 상태

- [ ] **5주차** · 사이클을 만들지 않는 간선 선택을 증명한다.
  - [Union-Find (유니온 파인드, Disjoint Set - 서로소 집합)](../../lv2-intermediate/02-graph-algorithms/union-find/) → [1976 여행 가자](https://acmicpc.net/problem/1976)
  - [Kruskal's Algorithm (크루스칼 알고리즘, 최소 스패닝 트리)](../../lv2-intermediate/02-graph-algorithms/kruskal/) → [1197 최소 스패닝 트리](https://acmicpc.net/problem/1197)
  - 복습 · 1주차 2606번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **6주차** · 힙에서 오래된 거리 후보를 버리는 이유를 설명한다.
  - [Priority Queue (우선순위 큐)와 힙](../../lv1-elementary/01-data-structures/priority-queue/) → [2075 N번째 큰 수](https://acmicpc.net/problem/2075)
  - [Dijkstra's Algorithm (다익스트라 알고리즘)](../../lv2-intermediate/01-shortest-path/dijkstra/) → [1238 파티](https://acmicpc.net/problem/1238)
  - 복습 · 2주차 2178번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **7주차** · 의존 관계가 있는 점화식의 계산 순서를 정한다.
  - [Topological Sort (위상 정렬)](../../lv2-intermediate/02-graph-algorithms/topological-sort/) → [2623 음악프로그램](https://acmicpc.net/problem/2623)
  - [DP Practice (1차원·2차원 DP 연습)](../../lv1-elementary/07-algorithm-paradigms/dp-practice/) → [1932 정수 삼각형](https://acmicpc.net/problem/1932)
  - 복습 · 3주차 15649번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **8주차** · 물건의 중복 사용과 같은 값의 중복 선택을 막는다.
  - [Knapsack Problem (배낭 문제)](../../lv2-intermediate/04-dynamic-programming/knapsack/) → [12865 평범한 배낭](https://acmicpc.net/problem/12865)
  - [LIS (가장 긴 증가하는 부분 수열)](../../lv2-intermediate/04-dynamic-programming/lis/) → [12015 가장 긴 증가하는 부분 수열 2](https://acmicpc.net/problem/12015)
  - 복습 · 4주차 11726번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 새 문제에서 정점과 간선 또는 DP 상태를 10분 안에 정한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 9~12주 · 트리와 구간

- [ ] **9주차** · 부모와 자식의 계산 순서를 구분한다.
  - [Tree (트리)](../../lv1-elementary/05-graph-basics/tree/) → [1068 트리](https://acmicpc.net/problem/1068)
  - [Tree Traversal (트리 순회)](../../lv1-elementary/05-graph-basics/tree-traversal/) → [9934 완전 이진 트리](https://acmicpc.net/problem/9934)
  - 복습 · 5주차 1197번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **10주차** · 서브트리 둘을 잇는 최적 경로를 그린다.
  - [Tree Diameter (트리의 지름)](../../lv2-intermediate/03-trees/tree-diameter/) → [1967 트리의 지름](https://acmicpc.net/problem/1967)
  - [Tree DP (트리 DP)](../../lv2-intermediate/03-trees/tree-dp/) → [2533 사회망 서비스(SNS)](https://acmicpc.net/problem/2533)
  - 복습 · 6주차 1238번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **11주차** · 구간 합과 구간 최솟값의 갱신 차이를 설명한다.
  - [Fenwick Tree (펜윅 트리, Binary Indexed Tree)](../../lv3-advanced/01-range-query-structures/fenwick-tree/) → [2042 구간 합 구하기](https://acmicpc.net/problem/2042)
  - [Segment Tree (세그먼트 트리, 구간 트리)](../../lv3-advanced/01-range-query-structures/segment-tree/) → [2357 최솟값과 최댓값](https://acmicpc.net/problem/2357)
  - 복습 · 7주차 1932번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **12주차** · 서브트리 구간과 두 정점의 공통 조상을 손으로 찾는다.
  - [서브트리 평탄화 (Subtree Flattening)](../../lv3-advanced/03-graph-advanced/subtree-flattening/) → [14268 회사 문화 2](https://acmicpc.net/problem/14268)
  - [LCA (최소 공통 조상, Lowest Common Ancestor)](../../lv3-advanced/03-graph-advanced/lca/) → [11438 LCA 2](https://acmicpc.net/problem/11438)
  - 복습 · 8주차 12015번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 배열 위치, 원래 정점 번호와 트리 노드 번호를 구별한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 13~16주 · 응용 그래프와 문자열

- [ ] **13주차** · 추가 정보가 필요한 경우와 가중치가 다른 경우를 구분한다.
  - [State-Space BFS (상태 공간 BFS)](../../lv2-intermediate/01-shortest-path/state-space-bfs/) → [1600 말이 되고픈 원숭이](https://acmicpc.net/problem/1600)
  - [0-1 BFS (0-1 너비 우선 탐색)](../../lv2-intermediate/01-shortest-path/zero-one-bfs/) → [13549 숨바꼭질 3](https://acmicpc.net/problem/13549)
  - 복습 · 9주차 9934번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **14주차** · 음수 사이클 영향과 도달 불가를 분리한다.
  - [Bellman-Ford Algorithm (벨만-포드 알고리즘)](../../lv2-intermediate/01-shortest-path/bellman-ford/) → [1865 웜홀](https://acmicpc.net/problem/1865)
  - [Floyd-Warshall Algorithm (플로이드-워셜 알고리즘)](../../lv2-intermediate/01-shortest-path/floyd-warshall/) → [11404 플로이드](https://acmicpc.net/problem/11404)
  - 복습 · 10주차 2533번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **15주차** · 한 절을 두 함의로 바꾸고 모순 조건을 확인한다.
  - [SCC (강한 연결 요소, Strongly Connected Components)](../../lv3-advanced/03-graph-advanced/scc/) → [4196 도미노](https://acmicpc.net/problem/4196)
  - [2-SAT](../../lv3-advanced/03-graph-advanced/two-sat/) → [11280 2-SAT - 3](https://acmicpc.net/problem/11280)
  - 복습 · 11주차 2357번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **16주차** · 접두사 상태를 하나의 패턴과 여러 패턴에서 비교한다.
  - [KMP Algorithm (KMP 알고리즘)](../../lv2-intermediate/07-strings/kmp/) → [1786 찾기](https://acmicpc.net/problem/1786)
  - [Trie (트라이, 접두사 트리)](../../lv2-intermediate/07-strings/trie/) → [14725 개미굴](https://acmicpc.net/problem/14725)
  - 복습 · 12주차 11438번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 낯선 문제에 같은 알고리즘을 적용할 수 있는 전제와 반례를 설명한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 17~20주 · 정수론과 조합

- [ ] **17주차** · 지수의 비트를 따라 곱셈 횟수를 센다.
  - [Prime Factorization (소인수분해)](../../lv1-elementary/06-number-theory/prime-factorization/) → [2312 수 복원하기](https://acmicpc.net/problem/2312)
  - [Fast Exponentiation (빠른 거듭제곱)](../../lv2-intermediate/05-divide-and-conquer/fast-exponentiation/) → [10830 행렬 제곱](https://acmicpc.net/problem/10830)
  - 복습 · 13주차 13549번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **18주차** · 역원이 없는 예를 만들고 예외 분기를 정한다.
  - [Fermat's Little Theorem (페르마의 소정리)](../../lv2-intermediate/06-number-theory/fermat-little-theorem/) → [13172 Σ](https://acmicpc.net/problem/13172)
  - [Modular Inverse (모듈러 역원)](../../lv2-intermediate/06-number-theory/modular-inverse/) → [14565 역원(Inverse) 구하기](https://acmicpc.net/problem/14565)
  - 복습 · 14주차 11404번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **19주차** · 같은 원소를 여러 번 센 횟수를 계산한다.
  - [nCr mod p (조합 mod 소수)](../../lv2-intermediate/06-number-theory/ncr-mod/) → [11051 이항 계수 2](https://acmicpc.net/problem/11051)
  - [포함배제 원리 (Inclusion–Exclusion)](../../lv2-intermediate/06-number-theory/inclusion-exclusion/) → [9359 서로소](https://acmicpc.net/problem/9359)
  - 복습 · 15주차 11280번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **20주차** · 합동식 병합과 소수 진법 분해의 조건을 구별한다.
  - [Chinese Remainder Theorem (중국인의 나머지 정리)](../../lv3-advanced/02-number-theory/chinese-remainder-theorem/) → [6064 카잉 달력](https://acmicpc.net/problem/6064)
  - [뤼카 정리와 이항 계수의 일반화 (Lucas' Theorem)](../../lv4-expert/01-number-theory/lucas-theorem/) → [11402 이항 계수 4](https://acmicpc.net/problem/11402)
  - 복습 · 16주차 14725번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 법의 소수 여부와 역원의 존재를 판정해 잘못된 나눗셈을 반박한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 21~24주 · 부분 점수에서 완전한 풀이로

- [ ] **21주차** · 절반씩 나눠도 필요한 정보가 남는지 설명한다.
  - [Bitmask DP (비트마스크 DP)](../../lv2-intermediate/04-dynamic-programming/bitmask-dp/) → [2098 외판원 순회](https://acmicpc.net/problem/2098)
  - [중간에서 만나기 (Meet in the Middle)](../../lv3-advanced/06-query-techniques/meet-in-the-middle/) → [1450 냅색문제](https://acmicpc.net/problem/1450)
  - 복습 · 17주차 10830번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **22주차** · 구간 전체를 채우는 조건과 일부만 고르는 조건을 구별한다.
  - [Interval DP (구간 DP)](../../lv2-intermediate/04-dynamic-programming/interval-dp/) → [11049 행렬 곱셈 순서](https://acmicpc.net/problem/11049)
  - [Weighted Interval Scheduling (가중 구간 스케줄링)](../../lv2-intermediate/09-problem-construction/weighted-interval-scheduling/) → [19623 회의실 배정 4](https://acmicpc.net/problem/19623)
  - 복습 · 18주차 14565번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **23주차** · 왼쪽과 오른쪽에 걸친 해를 빠뜨리지 않았는지 증명한다.
  - [Divide and Conquer (분할 정복)](../../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/) → [1074 Z](https://acmicpc.net/problem/1074)
  - [가장 가까운 두 점 (Closest Pair)](../../lv3-advanced/04-geometry/closest-pair/) → [5620 가장 가까운 두 점의 거리](https://acmicpc.net/problem/5620)
  - 복습 · 19주차 9359번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **24주차** · 정렬 기준이 같은 사건의 처리 순서를 정한다.
  - [Coordinate Compression (좌표 압축)](../../lv2-intermediate/08-search-techniques/coordinate-compression/) → [1015 수열 정렬](https://acmicpc.net/problem/1015)
  - [Sweep Line (스위핑)](../../lv2-intermediate/08-search-techniques/sweeping/) → [1689 겹치는 선분](https://acmicpc.net/problem/1689)
  - 복습 · 20주차 11402번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 작은 입력용 검산기와 빠른 풀이를 같은 난수 입력에 실행한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 25~28주 · 팀 대회의 모델링

- [ ] **25주차** · 왼쪽과 오른쪽 정점의 의미를 적고 증가 경로를 찾는다.
  - [Bipartite Graph (이분 그래프)](../../lv2-intermediate/02-graph-algorithms/bipartite-graph/) → [1707 이분 그래프](https://acmicpc.net/problem/1707)
  - [Bipartite Matching (이분 매칭)](../../lv3-advanced/03-graph-advanced/bipartite-matching/) → [11376 열혈강호 2](https://acmicpc.net/problem/11376)
  - 복습 · 21주차 1450번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **26주차** · 경로 수와 경로 비용이 충돌하는 예를 만든다.
  - [Dinic's Algorithm (디닉 알고리즘, 네트워크 플로우)](../../lv3-advanced/03-graph-advanced/dinic/) → [6086 최대 유량](https://acmicpc.net/problem/6086)
  - [최소 비용 최대 유량 (Min-Cost Max-Flow, MCMF)](../../lv4-expert/04-flow-matching/min-cost-max-flow/) → [11405 책 구매하기](https://acmicpc.net/problem/11405)
  - 복습 · 22주차 19623번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **27주차** · 끝점 접촉과 공선 겹침을 분리한다.
  - [CCW (반시계 판정)와 외적](../../lv3-advanced/04-geometry/ccw/) → [2166 다각형의 면적](https://acmicpc.net/problem/2166)
  - [선분 교차 (Segment Intersection)](../../lv3-advanced/04-geometry/segment-intersection/) → [17387 선분 교차 2](https://acmicpc.net/problem/17387)
  - 복습 · 23주차 5620번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **28주차** · 방향이 바뀌는 순서와 포인터의 단조성을 확인한다.
  - [Convex Hull (볼록 껍질)](../../lv3-advanced/04-geometry/convex-hull/) → [4181 Convex Hull](https://acmicpc.net/problem/4181)
  - [회전하는 캘리퍼스와 최소 폭](../../lv3-advanced/04-geometry/calipers-width/) → [4225 쓰레기 슈트](https://acmicpc.net/problem/4225)
  - 복습 · 24주차 1689번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 한 사람은 모델을 설명하고 다른 사람은 작은 검산 예를 만든 뒤 역할을 바꾼다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 29~32주 · 팀 대회의 선택과 검산

- [ ] **29주차** · 다수 패턴 검색과 하나의 긴 문자열 색인을 나눈다.
  - [아호-코라식 (Aho-Corasick)](../../lv3-advanced/05-strings-advanced/aho-corasick/) → [10256 돌연변이](https://acmicpc.net/problem/10256)
  - [접미사 배열과 LCP 배열 (Suffix Array, LCP Array)](../../lv3-advanced/05-strings-advanced/suffix-array-lcp/) → [9248 Suffix Array](https://acmicpc.net/problem/9248)
  - 복습 · 25주차 11376번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **30주차** · 질의 순서를 바꿔도 되는 조건을 설명한다.
  - [Lazy Propagation (느리게 갱신되는 세그먼트 트리)](../../lv3-advanced/01-range-query-structures/lazy-propagation/) → [10999 구간 합 구하기 2](https://acmicpc.net/problem/10999)
  - [오프라인 정렬 쿼리와 펜윅 트리](../../lv3-advanced/06-query-techniques/offline-sorting-queries/) → [13537 수열과 쿼리 1](https://acmicpc.net/problem/13537)
  - 복습 · 26주차 11405번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **31주차** · 첫 항 번호와 특성다항식 계수 순서를 검산한다.
  - [행렬 거듭제곱 (Matrix Exponentiation)](../../lv3-advanced/07-dp-advanced/matrix-exponentiation/) → [11444 피보나치 수 6](https://acmicpc.net/problem/11444)
  - [키타마사 (Kitamasa) — 선형 점화식의 n 번째 항](../../lv4-expert/06-misc/kitamasa/) → [2133 타일 채우기](https://acmicpc.net/problem/2133)
  - 복습 · 27주차 17387번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **32주차** · 독립된 게임과 순서에 따라 점수가 달라지는 게임을 구분한다.
  - [스프라그-그런디 정리 (Sprague–Grundy Theorem)](../../lv4-expert/06-misc/sprague-grundy/) → [16895 님 게임 3](https://acmicpc.net/problem/16895)
  - [Game DP (두 사람이 최선으로 플레이하는 게임 DP)](../../lv2-intermediate/04-dynamic-programming/game-dp/) → [9656 돌 게임 2](https://acmicpc.net/problem/9656)
  - 복습 · 28주차 4225번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 풀이를 읽기 전 담당자와 예상 시간을 정하고 실패한 접근을 인수인계한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 최종 점검

- [ ] [실전 모의 대회 제4회](../mock-contests.md#제4회)를 제한 시간 안에 치르고, 이미 푼 세트라면 [기출 종합 평가](../contest-review.md)를 사용합니다.
- [ ] 실패 유형을 모델링, 증명, 구현, 시간 관리로 나누어 적습니다.
- [ ] 일주일 뒤 미해결 문제를 다시 풀거나, 전부 풀었다면 가장 오래 걸린 문제의 다른 풀이를 검산합니다.
