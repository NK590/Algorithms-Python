# Diamond 이상 · 40주 이상

[모든 경로](README.md) · 주당 16시간 기준 · 선수 경험은 이분 탐색, BFS, DP, 힙, 유니온 파인드와 최단 경로

각 주의 두 단원과 연결된 두 문제를 순서대로 풉니다. 복습은 이전 풀이를 닫고 진행하세요. 체크 표시는 개인 사본에서 바꿀 수 있습니다. 매주 틀린 입력 한 개와 수정 이유를 남기세요.

## 1~4주 · 수학적 관찰과 증명

- [ ] **1주차** · 수의 범위와 질의 수에 맞춰 전처리를 결정한다.
  - [Euclidean Algorithm (유클리드 호제법)](../../lv1-elementary/06-number-theory/euclidean-algorithm/) → [1735 분수 합](https://acmicpc.net/problem/1735)
  - [Sieve of Eratosthenes (에라토스테네스의 체)](../../lv1-elementary/06-number-theory/sieve-of-eratosthenes/) → [2960 에라토스테네스의 체](https://acmicpc.net/problem/2960)
  - 복습 · 오늘 푼 첫 문제를 하루 뒤에 다시 풉니다.
- [ ] **2주차** · 항상 보존되는 양과 변화하는 양을 구분한다.
  - [비둘기집 원리와 배수 구간](../../lv1-elementary/06-number-theory/pigeonhole/) → [10986 나머지 합](https://acmicpc.net/problem/10986)
  - [불변량과 홀짝성](../../lv1-elementary/07-algorithm-paradigms/parity-invariant/) → [9656 돌 게임 2](https://acmicpc.net/problem/9656)
  - 복습 · 1주차 2960번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **3주차** · 부분집합의 추가와 삭제를 이진수로 추적한다.
  - [Bitwise Operators (비트 연산자)](../../lv1-elementary/09-bit-manipulation/bitwise-operators/) → [1094 막대기](https://acmicpc.net/problem/1094)
  - [Bitmask (비트마스킹)](../../lv1-elementary/09-bit-manipulation/bitmask/) → [1182 부분수열의 합](https://acmicpc.net/problem/1182)
  - 복습 · 2주차 9656번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **4주차** · 구성이 가능한 경계의 바로 바깥을 검산한다.
  - [구성 알고리즘 (Constructive Algorithms)](../../lv2-intermediate/09-problem-construction/constructive-algorithms/) → [12970 AB](https://acmicpc.net/problem/12970)
  - [Greedy Patterns (대표 그리디 유형)](../../lv1-elementary/07-algorithm-paradigms/greedy-patterns/) → [1715 카드 정렬하기](https://acmicpc.net/problem/1715)
  - 복습 · 3주차 1182번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 반례를 찾고, 고친 풀이의 필요조건과 충분조건을 모두 쓴다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 5~8주 · 트리와 구간

- [ ] **5주차** · 부모와 자식의 계산 순서를 구분한다.
  - [Tree (트리)](../../lv1-elementary/05-graph-basics/tree/) → [1068 트리](https://acmicpc.net/problem/1068)
  - [Tree Traversal (트리 순회)](../../lv1-elementary/05-graph-basics/tree-traversal/) → [9934 완전 이진 트리](https://acmicpc.net/problem/9934)
  - 복습 · 1주차 2960번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **6주차** · 서브트리 둘을 잇는 최적 경로를 그린다.
  - [Tree Diameter (트리의 지름)](../../lv2-intermediate/03-trees/tree-diameter/) → [1967 트리의 지름](https://acmicpc.net/problem/1967)
  - [Tree DP (트리 DP)](../../lv2-intermediate/03-trees/tree-dp/) → [2533 사회망 서비스(SNS)](https://acmicpc.net/problem/2533)
  - 복습 · 2주차 9656번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **7주차** · 구간 합과 구간 최솟값의 갱신 차이를 설명한다.
  - [Fenwick Tree (펜윅 트리, Binary Indexed Tree)](../../lv3-advanced/01-range-query-structures/fenwick-tree/) → [2042 구간 합 구하기](https://acmicpc.net/problem/2042)
  - [Segment Tree (세그먼트 트리, 구간 트리)](../../lv3-advanced/01-range-query-structures/segment-tree/) → [2357 최솟값과 최댓값](https://acmicpc.net/problem/2357)
  - 복습 · 3주차 1182번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **8주차** · 서브트리 구간과 두 정점의 공통 조상을 손으로 찾는다.
  - [서브트리 평탄화 (Subtree Flattening)](../../lv3-advanced/03-graph-advanced/subtree-flattening/) → [14268 회사 문화 2](https://acmicpc.net/problem/14268)
  - [LCA (최소 공통 조상, Lowest Common Ancestor)](../../lv3-advanced/03-graph-advanced/lca/) → [11438 LCA 2](https://acmicpc.net/problem/11438)
  - 복습 · 4주차 1715번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 배열 위치, 원래 정점 번호와 트리 노드 번호를 구별한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 9~12주 · 응용 그래프와 문자열

- [ ] **9주차** · 추가 정보가 필요한 경우와 가중치가 다른 경우를 구분한다.
  - [State-Space BFS (상태 공간 BFS)](../../lv2-intermediate/01-shortest-path/state-space-bfs/) → [1600 말이 되고픈 원숭이](https://acmicpc.net/problem/1600)
  - [0-1 BFS (0-1 너비 우선 탐색)](../../lv2-intermediate/01-shortest-path/zero-one-bfs/) → [13549 숨바꼭질 3](https://acmicpc.net/problem/13549)
  - 복습 · 5주차 9934번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **10주차** · 음수 사이클 영향과 도달 불가를 분리한다.
  - [Bellman-Ford Algorithm (벨만-포드 알고리즘)](../../lv2-intermediate/01-shortest-path/bellman-ford/) → [1865 웜홀](https://acmicpc.net/problem/1865)
  - [Floyd-Warshall Algorithm (플로이드-워셜 알고리즘)](../../lv2-intermediate/01-shortest-path/floyd-warshall/) → [11404 플로이드](https://acmicpc.net/problem/11404)
  - 복습 · 6주차 2533번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **11주차** · 한 절을 두 함의로 바꾸고 모순 조건을 확인한다.
  - [SCC (강한 연결 요소, Strongly Connected Components)](../../lv3-advanced/03-graph-advanced/scc/) → [4196 도미노](https://acmicpc.net/problem/4196)
  - [2-SAT](../../lv3-advanced/03-graph-advanced/two-sat/) → [11280 2-SAT - 3](https://acmicpc.net/problem/11280)
  - 복습 · 7주차 2357번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **12주차** · 접두사 상태를 하나의 패턴과 여러 패턴에서 비교한다.
  - [KMP Algorithm (KMP 알고리즘)](../../lv2-intermediate/07-strings/kmp/) → [1786 찾기](https://acmicpc.net/problem/1786)
  - [Trie (트라이, 접두사 트리)](../../lv2-intermediate/07-strings/trie/) → [14725 개미굴](https://acmicpc.net/problem/14725)
  - 복습 · 8주차 11438번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 낯선 문제에 같은 알고리즘을 적용할 수 있는 전제와 반례를 설명한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 13~16주 · 정수론과 조합

- [ ] **13주차** · 지수의 비트를 따라 곱셈 횟수를 센다.
  - [Prime Factorization (소인수분해)](../../lv1-elementary/06-number-theory/prime-factorization/) → [2312 수 복원하기](https://acmicpc.net/problem/2312)
  - [Fast Exponentiation (빠른 거듭제곱)](../../lv2-intermediate/05-divide-and-conquer/fast-exponentiation/) → [10830 행렬 제곱](https://acmicpc.net/problem/10830)
  - 복습 · 9주차 13549번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **14주차** · 역원이 없는 예를 만들고 예외 분기를 정한다.
  - [Fermat's Little Theorem (페르마의 소정리)](../../lv2-intermediate/06-number-theory/fermat-little-theorem/) → [13172 Σ](https://acmicpc.net/problem/13172)
  - [Modular Inverse (모듈러 역원)](../../lv2-intermediate/06-number-theory/modular-inverse/) → [14565 역원(Inverse) 구하기](https://acmicpc.net/problem/14565)
  - 복습 · 10주차 11404번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **15주차** · 같은 원소를 여러 번 센 횟수를 계산한다.
  - [nCr mod p (조합 mod 소수)](../../lv2-intermediate/06-number-theory/ncr-mod/) → [11051 이항 계수 2](https://acmicpc.net/problem/11051)
  - [포함배제 원리 (Inclusion–Exclusion)](../../lv2-intermediate/06-number-theory/inclusion-exclusion/) → [9359 서로소](https://acmicpc.net/problem/9359)
  - 복습 · 11주차 11280번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **16주차** · 합동식 병합과 소수 진법 분해의 조건을 구별한다.
  - [Chinese Remainder Theorem (중국인의 나머지 정리)](../../lv3-advanced/02-number-theory/chinese-remainder-theorem/) → [6064 카잉 달력](https://acmicpc.net/problem/6064)
  - [뤼카 정리와 이항 계수의 일반화 (Lucas' Theorem)](../../lv4-expert/01-number-theory/lucas-theorem/) → [11402 이항 계수 4](https://acmicpc.net/problem/11402)
  - 복습 · 12주차 14725번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 법의 소수 여부와 역원의 존재를 판정해 잘못된 나눗셈을 반박한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 17~20주 · 부분 점수에서 완전한 풀이로

- [ ] **17주차** · 절반씩 나눠도 필요한 정보가 남는지 설명한다.
  - [Bitmask DP (비트마스크 DP)](../../lv2-intermediate/04-dynamic-programming/bitmask-dp/) → [2098 외판원 순회](https://acmicpc.net/problem/2098)
  - [중간에서 만나기 (Meet in the Middle)](../../lv3-advanced/06-query-techniques/meet-in-the-middle/) → [1450 냅색문제](https://acmicpc.net/problem/1450)
  - 복습 · 13주차 10830번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **18주차** · 구간 전체를 채우는 조건과 일부만 고르는 조건을 구별한다.
  - [Interval DP (구간 DP)](../../lv2-intermediate/04-dynamic-programming/interval-dp/) → [11049 행렬 곱셈 순서](https://acmicpc.net/problem/11049)
  - [Weighted Interval Scheduling (가중 구간 스케줄링)](../../lv2-intermediate/09-problem-construction/weighted-interval-scheduling/) → [19623 회의실 배정 4](https://acmicpc.net/problem/19623)
  - 복습 · 14주차 14565번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **19주차** · 왼쪽과 오른쪽에 걸친 해를 빠뜨리지 않았는지 증명한다.
  - [Divide and Conquer (분할 정복)](../../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/) → [1074 Z](https://acmicpc.net/problem/1074)
  - [가장 가까운 두 점 (Closest Pair)](../../lv3-advanced/04-geometry/closest-pair/) → [5620 가장 가까운 두 점의 거리](https://acmicpc.net/problem/5620)
  - 복습 · 15주차 9359번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **20주차** · 정렬 기준이 같은 사건의 처리 순서를 정한다.
  - [Coordinate Compression (좌표 압축)](../../lv2-intermediate/08-search-techniques/coordinate-compression/) → [1015 수열 정렬](https://acmicpc.net/problem/1015)
  - [Sweep Line (스위핑)](../../lv2-intermediate/08-search-techniques/sweeping/) → [1689 겹치는 선분](https://acmicpc.net/problem/1689)
  - 복습 · 16주차 11402번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 작은 입력용 검산기와 빠른 풀이를 같은 난수 입력에 실행한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 21~24주 · 팀 대회의 모델링

- [ ] **21주차** · 왼쪽과 오른쪽 정점의 의미를 적고 증가 경로를 찾는다.
  - [Bipartite Graph (이분 그래프)](../../lv2-intermediate/02-graph-algorithms/bipartite-graph/) → [1707 이분 그래프](https://acmicpc.net/problem/1707)
  - [Bipartite Matching (이분 매칭)](../../lv3-advanced/03-graph-advanced/bipartite-matching/) → [11376 열혈강호 2](https://acmicpc.net/problem/11376)
  - 복습 · 17주차 1450번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **22주차** · 경로 수와 경로 비용이 충돌하는 예를 만든다.
  - [Dinic's Algorithm (디닉 알고리즘, 네트워크 플로우)](../../lv3-advanced/03-graph-advanced/dinic/) → [6086 최대 유량](https://acmicpc.net/problem/6086)
  - [최소 비용 최대 유량 (Min-Cost Max-Flow, MCMF)](../../lv4-expert/04-flow-matching/min-cost-max-flow/) → [11405 책 구매하기](https://acmicpc.net/problem/11405)
  - 복습 · 18주차 19623번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **23주차** · 끝점 접촉과 공선 겹침을 분리한다.
  - [CCW (반시계 판정)와 외적](../../lv3-advanced/04-geometry/ccw/) → [2166 다각형의 면적](https://acmicpc.net/problem/2166)
  - [선분 교차 (Segment Intersection)](../../lv3-advanced/04-geometry/segment-intersection/) → [17387 선분 교차 2](https://acmicpc.net/problem/17387)
  - 복습 · 19주차 5620번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **24주차** · 방향이 바뀌는 순서와 포인터의 단조성을 확인한다.
  - [Convex Hull (볼록 껍질)](../../lv3-advanced/04-geometry/convex-hull/) → [4181 Convex Hull](https://acmicpc.net/problem/4181)
  - [회전하는 캘리퍼스와 최소 폭](../../lv3-advanced/04-geometry/calipers-width/) → [4225 쓰레기 슈트](https://acmicpc.net/problem/4225)
  - 복습 · 20주차 1689번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 한 사람은 모델을 설명하고 다른 사람은 작은 검산 예를 만든 뒤 역할을 바꾼다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 25~28주 · 팀 대회의 선택과 검산

- [ ] **25주차** · 다수 패턴 검색과 하나의 긴 문자열 색인을 나눈다.
  - [아호-코라식 (Aho-Corasick)](../../lv3-advanced/05-strings-advanced/aho-corasick/) → [10256 돌연변이](https://acmicpc.net/problem/10256)
  - [접미사 배열과 LCP 배열 (Suffix Array, LCP Array)](../../lv3-advanced/05-strings-advanced/suffix-array-lcp/) → [9248 Suffix Array](https://acmicpc.net/problem/9248)
  - 복습 · 21주차 11376번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **26주차** · 질의 순서를 바꿔도 되는 조건을 설명한다.
  - [Lazy Propagation (느리게 갱신되는 세그먼트 트리)](../../lv3-advanced/01-range-query-structures/lazy-propagation/) → [10999 구간 합 구하기 2](https://acmicpc.net/problem/10999)
  - [오프라인 정렬 쿼리와 펜윅 트리](../../lv3-advanced/06-query-techniques/offline-sorting-queries/) → [13537 수열과 쿼리 1](https://acmicpc.net/problem/13537)
  - 복습 · 22주차 11405번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **27주차** · 첫 항 번호와 특성다항식 계수 순서를 검산한다.
  - [행렬 거듭제곱 (Matrix Exponentiation)](../../lv3-advanced/07-dp-advanced/matrix-exponentiation/) → [11444 피보나치 수 6](https://acmicpc.net/problem/11444)
  - [키타마사 (Kitamasa) — 선형 점화식의 n 번째 항](../../lv4-expert/06-misc/kitamasa/) → [2133 타일 채우기](https://acmicpc.net/problem/2133)
  - 복습 · 23주차 17387번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **28주차** · 독립된 게임과 순서에 따라 점수가 달라지는 게임을 구분한다.
  - [스프라그-그런디 정리 (Sprague–Grundy Theorem)](../../lv4-expert/06-misc/sprague-grundy/) → [16895 님 게임 3](https://acmicpc.net/problem/16895)
  - [Game DP (두 사람이 최선으로 플레이하는 게임 DP)](../../lv2-intermediate/04-dynamic-programming/game-dp/) → [9655 돌 게임](https://acmicpc.net/problem/9655)
  - 복습 · 24주차 4225번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 풀이를 읽기 전 담당자와 예상 시간을 정하고 실패한 접근을 인수인계한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 29~32주 · 고난도 자료구조

- [ ] **29주차** · 같은 순위 질의를 버전 차와 구간 분할로 푼다.
  - [퍼시스턴트 세그먼트 트리 (Persistent Segment Tree)](../../lv4-expert/03-advanced-data-structures/persistent-segment-tree/) → [16978 수열과 쿼리 22](https://acmicpc.net/problem/16978)
  - [웨이블릿 트리 (Wavelet Tree) / 웨이블릿 행렬 (Wavelet Matrix)](../../lv4-expert/03-advanced-data-structures/wavelet-tree/) → [14897 서로 다른 수와 쿼리 1](https://acmicpc.net/problem/14897)
  - 복습 · 25주차 9248번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **30주차** · 경로를 조각내는 근거와 거리를 분해하는 근거를 비교한다.
  - [헤비-라이트 분할 (Heavy-Light Decomposition, HLD)](../../lv4-expert/02-tree-decomposition/heavy-light-decomposition/) → [3176 도로 네트워크](https://acmicpc.net/problem/3176)
  - [센트로이드 분해 (Centroid Decomposition)](../../lv4-expert/02-tree-decomposition/centroid-decomposition/) → [20297 Confuzzle](https://acmicpc.net/problem/20297)
  - 복습 · 26주차 13537번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **31주차** · 모든 자손과 선택된 정점만 필요한 상황을 구분한다.
  - [DSU on Tree와 빈도 바구니](../../lv4-expert/02-tree-decomposition/dsu-on-tree/) → [25549 트리의 MEX](https://acmicpc.net/problem/25549)
  - [가상 트리와 거리 합](../../lv4-expert/02-tree-decomposition/virtual-tree/) → [1761 정점들의 거리](https://acmicpc.net/problem/1761)
  - 복습 · 27주차 2133번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **32주차** · 단조성이 필요한 탐색과 시간을 나눠 되돌리는 탐색을 비교한다.
  - [병렬 이분 탐색 (Parallel Binary Search)](../../lv4-expert/03-advanced-data-structures/parallel-binary-search/) → [16074 Mountaineers](https://acmicpc.net/problem/16074)
  - [오프라인 동적 연결성 (Offline Dynamic Connectivity)](../../lv5-master/04-offline-dynamic/offline-dynamic-connectivity/) → [16911 그래프와 쿼리](https://acmicpc.net/problem/16911)
  - 복습 · 28주차 9655번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 질의가 오프라인이어도 되는 이유와 버전별 메모리 사용량을 산출한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 33~36주 · 대수와 변환

- [ ] **33주차** · 소수 판정과 실제 인수 찾기를 구별한다.
  - [밀러-라빈 소수 판정법 (Miller–Rabin Primality Test)](../../lv4-expert/01-number-theory/miller-rabin/) → [5615 아파트 임대](https://acmicpc.net/problem/5615)
  - [폴라드 로 (Pollard's rho)](../../lv4-expert/01-number-theory/pollard-rho/) → [4149 큰 수 소인수분해](https://acmicpc.net/problem/4149)
  - 복습 · 29주차 14897번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **34주차** · 변환 길이와 단위근의 차수를 점검한다.
  - [원시근과 단위근](../../lv4-expert/01-number-theory/primitive-root/) → [11689 GCD(n, k) = 1](https://acmicpc.net/problem/11689)
  - [FFT / NTT (고속 푸리에 변환, 수론 변환)](../../lv4-expert/01-number-theory/fft-ntt/) → [10531 Golf Bot](https://acmicpc.net/problem/10531)
  - 복습 · 30주차 20297번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **35주차** · 부분집합 합과 XOR 합성곱을 작은 표로 비교한다.
  - [Subset Zeta Transform (부분집합 제타 변환과 SOS DP)](../../lv4-expert/06-misc/subset-zeta-transform/) → [18719 Binomial](https://acmicpc.net/problem/18719)
  - [월시–하다마르 변환과 XOR 합성곱](../../lv4-expert/01-number-theory/walsh-hadamard/) → [25563 AND, OR, XOR](https://acmicpc.net/problem/25563)
  - 복습 · 31주차 1761번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **36주차** · 복원한 점화식과 다항식 역원을 다음 항으로 검증한다.
  - [벌레캠프–매시 (Berlekamp–Massey)](../../lv5-master/03-algebra/berlekamp-massey/) → [13976 타일 채우기 2](https://acmicpc.net/problem/13976)
  - [다항식 연산 (Polynomial Operations)](../../lv5-master/03-algebra/polynomial-operations/) → [26037 지수 · 로그와 테일러 다항식(Large)](https://acmicpc.net/problem/26037)
  - 복습 · 32주차 16911번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 작은 다항식의 계수를 손으로 계산해 빠른 곱셈과 대조한다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 37~40주 · 최상위 주제 선택

- [ ] **37주차** · 노출 전후의 중위 순서와 실제 경로를 비교한다.
  - [스플레이 트리 (Splay Tree)](../../lv4-expert/03-advanced-data-structures/splay-tree/) → [3444 Robotic Sort](https://acmicpc.net/problem/3444)
  - [링크-컷 트리 (Link-Cut Tree)](../../lv5-master/01-dynamic-trees/link-cut-tree/) → [2927 남극 탐험](https://acmicpc.net/problem/2927)
  - 복습 · 33주차 4149번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **38주차** · 크기가 큰 매칭과 무게가 큰 매칭이 다른 그래프를 만든다.
  - [블로섬 알고리즘 (Blossom Algorithm, Edmonds)](../../lv5-master/02-matching-matroid/blossom/) → [15737 일반 그래프 매칭](https://acmicpc.net/problem/15737)
  - [가중 일반 매칭과 원시-쌍대 블로섬](../../lv5-master/02-matching-matroid/weighted-blossom/) → [15741 일반 그래프 최대 가중치 매칭](https://acmicpc.net/problem/15741)
  - 복습 · 34주차 10531번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **39주차** · 접미 링크가 이동하는 대상과 압축 간선이 나타내는 문자열을 비교한다.
  - [회문 트리 (Eertree)](../../lv4-expert/05-strings/palindromic-tree/) → [10066 팰린드롬](https://acmicpc.net/problem/10066)
  - [접미사 트리의 간선 압축](../../lv5-master/06-strings/suffix-tree/) → [11479 서로 다른 부분 문자열의 개수 2](https://acmicpc.net/problem/11479)
  - 복습 · 35주차 25563번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **40주차** · 직선의 최솟값과 볼록 함수의 꺾이는 점을 구별한다.
  - [볼록 껍질 트릭 (Convex Hull Trick, CHT)](../../lv3-advanced/07-dp-advanced/convex-hull-trick/) → [6171 땅따먹기](https://acmicpc.net/problem/6171)
  - [기울기 트릭 (Slope Trick)](../../lv5-master/04-offline-dynamic/slope-trick/) → [13324 BOJ 수열 2](https://acmicpc.net/problem/13324)
  - 복습 · 36주차 26037번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 원 알고리즘과 교재 구현의 시간 차이를 설명하고 작은 대조 코드를 만든다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 최종 점검

- [ ] [실전 모의 대회 제5회](../mock-contests.md#제5회)를 제한 시간 안에 치르고, 이미 푼 세트라면 [기출 종합 평가](../contest-review.md)를 사용합니다.
- [ ] 실패 유형을 모델링, 증명, 구현, 시간 관리로 나누어 적습니다.
- [ ] 일주일 뒤 미해결 문제를 다시 풀거나, 전부 풀었다면 가장 오래 걸린 문제의 다른 풀이를 검산합니다.
