---
level: 3
name: 고급
tier: Platinum
summary: 구간 질의 자료구조, 고급 그래프(SCC·플로우), 문자열·기하 도구를 익힌다
---

# Lv3 · 고급 (Platinum)

여러 알고리즘을 조합하거나 자료구조를 직접 설계해야 풀리는 문제들이 나오는 단계입니다. Python으로는 시간 제한이 빠듯해지므로 구현 최적화도 함께 다룹니다.

- **학습 단계 표기**: Platinum. 특정 사이트의 문제 등급이 아니라 선수 지식과 구현 복잡도를 기준으로 읽습니다.
- **선수 지식**: Lv2 내용 (트리, 분할 정복, 모듈러 연산)
- **이 레벨을 마치면**: 세그먼트 트리 같은 자료구조를 직접 구현해 쿼리 문제를 풀 수 있다

## 어디서 시작할까

[Lv2 종합 복습](../docs/reference-guide.md#lv2-종합-복습) 뒤에는 [펜윅 트리](01-range-query-structures/fenwick-tree/)로 배열의 한 값이 달라질 때 누적 합을 고치는 비용을 비교하세요. 완전 탐색의 크기를 줄이는 방법부터 보고 싶다면 [중간에서 만나기](06-query-techniques/meet-in-the-middle/)로 시작할 수 있습니다.

## 개념 목록

<!-- INDEX:START -->
### [구간 질의 자료구조 (Range Query Structures)](01-range-query-structures/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [Fenwick Tree (펜윅 트리, Binary Indexed Tree)](01-range-query-structures/fenwick-tree/) | `done` | 갱신·질의 O(log n) | [prefix-sum](../lv1-elementary/04-range-techniques/prefix-sum/), [bitwise-operators](../lv1-elementary/09-bit-manipulation/bitwise-operators/), [coordinate-compression](../lv2-intermediate/08-search-techniques/coordinate-compression/) |
| [Segment Tree (세그먼트 트리, 구간 트리)](01-range-query-structures/segment-tree/) | `done` | 구축 O(n), 질의·갱신 O(log n) | [tree](../lv1-elementary/05-graph-basics/tree/), [divide-and-conquer](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/), [prefix-sum](../lv1-elementary/04-range-techniques/prefix-sum/) |
| [Lazy Propagation (느리게 갱신되는 세그먼트 트리)](01-range-query-structures/lazy-propagation/) | `done` | 구간 갱신·구간 질의 O(log n) | [segment-tree](01-range-query-structures/segment-tree/), [recursion-basics](../lv0-basics/06-recursion/recursion-basics/) |
| [Sparse Table (희소 배열)](01-range-query-structures/sparse-table/) | `done` | 구축 O(n log n), 질의 O(1) | [segment-tree](01-range-query-structures/segment-tree/), [bitwise-operators](../lv1-elementary/09-bit-manipulation/bitwise-operators/), [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/) |
| [희소 세그먼트 트리](01-range-query-structures/sparse-segment-tree/) | `done` | 연산당 O(log U) | [segment-tree](01-range-query-structures/segment-tree/) |

### [정수론 (Number Theory)](02-number-theory/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [Extended Euclidean Algorithm (확장 유클리드 호제법)](02-number-theory/extended-euclidean-algorithm/) | `done` | O(log min(a, b)) | [euclidean-algorithm](../lv1-elementary/06-number-theory/euclidean-algorithm/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/) |
| [Chinese Remainder Theorem (중국인의 나머지 정리)](02-number-theory/chinese-remainder-theorem/) | `done` | 식 하나를 합치는 데 O(log m) | [extended-euclidean-algorithm](02-number-theory/extended-euclidean-algorithm/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/) |
| [가우스 소거와 랭크](02-number-theory/gaussian-elimination/) | `done` | m행 n변수 O(mn min(m,n)) 분수 연산 | [modular-arithmetic](../lv0-basics/02-number-theory/modular-arithmetic/) |

### [고급 그래프 (Advanced Graph)](03-graph-advanced/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [LCA (최소 공통 조상, Lowest Common Ancestor)](03-graph-advanced/lca/) | `done` | 구축 O(n log n), 질의 O(log n) 또는 O(1) | [tree](../lv1-elementary/05-graph-basics/tree/), [bfs](../lv1-elementary/05-graph-basics/bfs/), [sparse-table](01-range-query-structures/sparse-table/), [functional-graph](../lv2-intermediate/02-graph-algorithms/functional-graph/) |
| [SCC (강한 연결 요소, Strongly Connected Components)](03-graph-advanced/scc/) | `done` | O(V+E) | [dfs](../lv1-elementary/05-graph-basics/dfs/), [topological-sort](../lv2-intermediate/02-graph-algorithms/topological-sort/) |
| [2-SAT](03-graph-advanced/two-sat/) | `done` | O(N + M) | [scc](03-graph-advanced/scc/), [graph](../lv1-elementary/05-graph-basics/graph/) |
| [단절점과 단절선 (Articulation Points & Bridges)](03-graph-advanced/articulation-and-bridges/) | `done` | O(V+E) | [dfs](../lv1-elementary/05-graph-basics/dfs/), [scc](03-graph-advanced/scc/) |
| [Dinic's Algorithm (디닉 알고리즘, 네트워크 플로우)](03-graph-advanced/dinic/) | `done` | O(V²E) | [bfs](../lv1-elementary/05-graph-basics/bfs/), [dfs](../lv1-elementary/05-graph-basics/dfs/), [graph](../lv1-elementary/05-graph-basics/graph/) |
| [Bipartite Matching (이분 매칭)](03-graph-advanced/bipartite-matching/) | `done` | Kuhn O(VE), 호프크로프트-카프 O(E√V) | [dfs](../lv1-elementary/05-graph-basics/dfs/), [bfs](../lv1-elementary/05-graph-basics/bfs/), [bipartite-graph](../lv2-intermediate/02-graph-algorithms/bipartite-graph/) |
| [서브트리 평탄화 (Subtree Flattening)](03-graph-advanced/subtree-flattening/) | `done` | O(n) 전처리, 갱신·조회당 O(log n) | [tree-traversal](../lv1-elementary/05-graph-basics/tree-traversal/), [fenwick-tree](01-range-query-structures/fenwick-tree/) |
| [가중 유니온 파인드 (Weighted Union-Find)](03-graph-advanced/weighted-union-find/) | `done` | O(α(n)) 분할 상환, 초기화 O(n) | [union-find](../lv2-intermediate/02-graph-algorithms/union-find/) |
| [상태 확장 다익스트라 (State-Space Dijkstra)](03-graph-advanced/state-space-dijkstra/) | `done` | O(V' + E' log(2+E')), 확장 그래프 기준 | [dijkstra](../lv2-intermediate/01-shortest-path/dijkstra/), [state-space-bfs](../lv2-intermediate/01-shortest-path/state-space-bfs/) |
| [작은 집합을 큰 집합에 병합하기 (Small-to-Large Merging)](03-graph-advanced/small-to-large/) | `done` | O(n + Q + M log(2+M)) 평균·상각, M은 초기 원소 출현 수 | [set-and-dict](../lv1-elementary/01-data-structures/set-and-dict/), [union-find](../lv2-intermediate/02-graph-algorithms/union-find/) |
| [정점 이중 연결 요소 (BCC)](03-graph-advanced/vertex-biconnected-components/) | `done` | O(V+E) | [articulation-and-bridges](03-graph-advanced/articulation-and-bridges/) |
| [블록-단절점 트리와 정점 삭제 질의](03-graph-advanced/block-cut-tree/) | `done` | 구축 O(V+E+T log T), 질의 O(log T) | [vertex-biconnected-components](03-graph-advanced/vertex-biconnected-components/), [lca](03-graph-advanced/lca/) |
| [K번째 최단 경로](03-graph-advanced/kth-shortest-walk/) | `done` | O(k(E+1) log(kE+2)+V) | [dijkstra](../lv2-intermediate/01-shortest-path/dijkstra/) |
| [간선 차단과 대체 경로](03-graph-advanced/replacement-paths/) | `done` | O(V(V+E) log(E+2)) | [dijkstra](../lv2-intermediate/01-shortest-path/dijkstra/), [path-reconstruction](../lv1-elementary/05-graph-basics/path-reconstruction/) |
| [차분 제약 시스템](03-graph-advanced/difference-constraints/) | `done` | O(VE+V) | [bellman-ford](../lv2-intermediate/01-shortest-path/bellman-ford/) |
| [최단 경로 개수와 DAG 전파](03-graph-advanced/shortest-path-count/) | `done` | O((V+E) log(E+2)) | [topological-sort](../lv2-intermediate/02-graph-algorithms/topological-sort/), [dijkstra](../lv2-intermediate/01-shortest-path/dijkstra/) |

### [기하 (Geometry)](04-geometry/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [CCW (반시계 판정)와 외적](04-geometry/ccw/) | `done` | 판정 O(1), 다각형 O(n) | [time-complexity](../lv0-basics/04-io-and-complexity/time-complexity/), [sort-with-key](../lv1-elementary/02-sorting/sort-with-key/) |
| [선분 교차 (Segment Intersection)](04-geometry/segment-intersection/) | `done` | 한 쌍 O(1), 모든 쌍 O(n²) | [ccw](04-geometry/ccw/), [union-find](../lv2-intermediate/02-graph-algorithms/union-find/) |
| [Convex Hull (볼록 껍질)](04-geometry/convex-hull/) | `done` | O(n log n) | [ccw](04-geometry/ccw/), [sort-with-key](../lv1-elementary/02-sorting/sort-with-key/) |
| [가장 가까운 두 점 (Closest Pair)](04-geometry/closest-pair/) | `done` | O(n log n) | [divide-and-conquer](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/), [merge-sort](../lv1-elementary/02-sorting/merge-sort/) |
| [직사각형 합집합 넓이 (Rectangle Union Area)](04-geometry/rectangle-union-sweep/) | `done` | O(n log n) | [sweeping](../lv2-intermediate/08-search-techniques/sweeping/), [segment-tree](01-range-query-structures/segment-tree/), [coordinate-compression](../lv2-intermediate/08-search-techniques/coordinate-compression/) |
| [회전하는 캘리퍼스와 최소 폭](04-geometry/calipers-width/) | `done` | O(h) | [convex-hull](04-geometry/convex-hull/) |

### [고급 문자열 (Advanced Strings)](05-strings-advanced/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [Z 알고리즘 (Z-algorithm)](05-strings-advanced/z-algorithm/) | `done` | O(n) | [kmp](../lv2-intermediate/07-strings/kmp/), [time-complexity](../lv0-basics/04-io-and-complexity/time-complexity/) |
| [매내처 알고리즘 (Manacher's Algorithm)](05-strings-advanced/manacher/) | `done` | O(n) | [z-algorithm](05-strings-advanced/z-algorithm/), [two-pointers](../lv1-elementary/04-range-techniques/two-pointers/), [time-complexity](../lv0-basics/04-io-and-complexity/time-complexity/) |
| [아호-코라식 (Aho-Corasick)](05-strings-advanced/aho-corasick/) | `done` | 구축 O(패턴 길이의 합), 탐색 O(본문 + 찾은 개수) | [trie](../lv2-intermediate/07-strings/trie/), [kmp](../lv2-intermediate/07-strings/kmp/) |
| [접미사 배열과 LCP 배열 (Suffix Array, LCP Array)](05-strings-advanced/suffix-array-lcp/) | `done` | 구축 O(n log² n) (이 구현), LCP O(n) | [z-algorithm](05-strings-advanced/z-algorithm/), [sort-with-key](../lv1-elementary/02-sorting/sort-with-key/), [sparse-table](01-range-query-structures/sparse-table/) |
| [삭제 가능한 이진 트라이](05-strings-advanced/binary-trie/) | `done` | 연산당 O(B) | [trie](../lv2-intermediate/07-strings/trie/), [bitmask](../lv1-elementary/09-bit-manipulation/bitmask/) |

### [쿼리 기법 (Query Techniques)](06-query-techniques/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [모스 알고리즘 (Mo's Algorithm)](06-query-techniques/mos-algorithm/) | `done` | O((n + q)√n) | [two-pointers](../lv1-elementary/04-range-techniques/two-pointers/), [sort-with-key](../lv1-elementary/02-sorting/sort-with-key/), [coordinate-compression](../lv2-intermediate/08-search-techniques/coordinate-compression/) |
| [제곱근 분할 (Sqrt Decomposition)](06-query-techniques/sqrt-decomposition/) | `done` | 질의·갱신 O(√n) | [prefix-sum](../lv1-elementary/04-range-techniques/prefix-sum/), [lower-upper-bound](../lv1-elementary/03-binary-search/lower-upper-bound/), [time-complexity](../lv0-basics/04-io-and-complexity/time-complexity/) |
| [중간에서 만나기 (Meet in the Middle)](06-query-techniques/meet-in-the-middle/) | `done` | O(2^(n/2) · n) | [bitmask](../lv1-elementary/09-bit-manipulation/bitmask/), [binary-search](../lv1-elementary/03-binary-search/binary-search/), [lower-upper-bound](../lv1-elementary/03-binary-search/lower-upper-bound/) |
| [오프라인 정렬 쿼리와 펜윅 트리](06-query-techniques/offline-sorting-queries/) | `done` | O(N log N + Q log Q + Q log N) | [fenwick-tree](01-range-query-structures/fenwick-tree/), [sweeping](../lv2-intermediate/08-search-techniques/sweeping/) |
| [마지막 등장 위치 쿼리](06-query-techniques/last-occurrence-queries/) | `done` | O((n+q) log(n+1)) | [offline-sorting-queries](06-query-techniques/offline-sorting-queries/) |

### [고급 DP (Advanced DP)](07-dp-advanced/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [자릿수 DP (Digit DP)](07-dp-advanced/digit-dp/) | `done` | O(자릿수 × 상태 수 × 진법) | [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/), [prefix-sum](../lv1-elementary/04-range-techniques/prefix-sum/) |
| [기댓값 DP (Expected Value DP)](07-dp-advanced/expected-value-dp/) | `done` | DAG 위 DP는 O(상태 수 × 전이 수), 연립방정식은 O(상태 수³) | [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/) |
| [분할 정복 최적화 (Divide and Conquer Optimization)](07-dp-advanced/divide-and-conquer-optimization/) | `done` | O(k n log n) | [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/), [divide-and-conquer](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/), [prefix-sum](../lv1-elementary/04-range-techniques/prefix-sum/) |
| [볼록 껍질 트릭 (Convex Hull Trick, CHT)](07-dp-advanced/convex-hull-trick/) | `done` | O(n) 또는 O(n log n) | [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/), [ccw](04-geometry/ccw/), [binary-search](../lv1-elementary/03-binary-search/binary-search/) |
| [행렬 거듭제곱 (Matrix Exponentiation)](07-dp-advanced/matrix-exponentiation/) | `done` | O(k³ log n) | [fast-exponentiation](../lv2-intermediate/05-divide-and-conquer/fast-exponentiation/), [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/) |
| [프로필 DP (Profile DP)](07-dp-advanced/profile-dp/) | `done` | O(HW × 2^W), W는 짧은 변 | [bitmask-dp](../lv2-intermediate/04-dynamic-programming/bitmask-dp/) |
| [크누스 최적화 (Knuth Optimization)](07-dp-advanced/knuth-optimization/) | `done` | O(n²) | [interval-dp](../lv2-intermediate/04-dynamic-programming/interval-dp/), [prefix-sum](../lv1-elementary/04-range-techniques/prefix-sum/) |
| [단조 덱으로 DP 최적화 (Monotone Deque DP)](07-dp-advanced/monotone-deque-dp/) | `done` | O(N) | [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/), [sliding-window](../lv2-intermediate/08-search-techniques/sliding-window/) |
| [부분집합 분할 DP와 3ⁿ 전이](07-dp-advanced/submask-partition/) | `done` | O(3ⁿ) | [bitmask-dp](../lv2-intermediate/04-dynamic-programming/bitmask-dp/) |
<!-- INDEX:END -->

## 다음 단계로 가기 전에

주어진 제한에서 처리하기 어려운 연산을 찾아 더 적은 연산으로 같은 답을 구하는 방법을 [Lv3 종합 복습](../docs/reference-guide.md#lv3-종합-복습)에서 직접 골라 보세요. 푼 뒤에는 [Lv4](../lv4-expert/)에서 관심 분야를 선택하세요. 트리 경로의 갱신·질의라면 [트리 분해](../lv4-expert/02-tree-decomposition/)가 이어집니다.


전체 커리큘럼과 개념 사이의 선행 관계는 [ROADMAP](../ROADMAP.md)에서 볼 수 있습니다.
