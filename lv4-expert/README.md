---
level: 4
name: 최상급
tier: Diamond
summary: 트리 분해, 영속·고급 자료구조, FFT, 정수론 심화 등 대회 상위권 도구를 다룬다
---

# Lv4 · 최상급 (Diamond)

대회 상위권에서 쓰이는 도구를 다루는 단계입니다. 모든 개념에 파이썬 참고 구현과, 순진한 방법·전수 탐색과 비교하는 테스트가 있습니다. 대회 제한 시간을 맞추기 어려운 주제는 각 개념의 "복잡도와 입력 크기 가이드"에 이 환경에서 측정한 한계를 적었습니다.

- **학습 단계 표기**: Diamond. 특정 사이트의 문제 등급이 아니라 선수 지식과 구현 복잡도를 기준으로 읽습니다.
- **선수 지식**: Lv3 내용
- **이 레벨을 마치면**: 고급 알고리즘의 아이디어와 적용 조건을 설명하고 참고 구현을 읽을 수 있다

## 분야별로 골라 읽기

아래 표에서 풀고 싶은 문제가 있는 행을 고르세요. 선수 단원의 작은 예제를 손으로 계산한 뒤 같은 답을 심화 구현으로 재현하면 그 분야의 백준 문제로 넘어갈 수 있습니다.

| 풀고 싶은 문제 | 선수 단원에서 심화 단원으로 | 백준에서 달라지는 작업 |
|---|---|---|
| 트리의 경로 갱신·질의 | [세그먼트 트리](../lv3-advanced/01-range-query-structures/segment-tree/)와 [LCA](../lv3-advanced/03-graph-advanced/lca/) → [헤비-라이트 분할](02-tree-decomposition/heavy-light-decomposition/) | 13510번은 간선 번호로 값을 바꾼다. 간선을 깊은 쪽 정점의 위치에 대응시키고, 경로의 마지막 사슬에서는 LCA 자체의 값을 제외한다. [연습문제](02-tree-decomposition/heavy-light-decomposition/problems.md) |
| 정적 수열의 구간 순위 | [좌표 압축](../lv2-intermediate/08-search-techniques/coordinate-compression/)과 [누적합](../lv1-elementary/04-range-techniques/prefix-sum/) → [웨이블릿 트리](03-advanced-data-structures/wavelet-tree/) | 7469번의 양 끝 포함 구간과 1부터 센 순위를 구현의 반열린 구간·0부터 센 순위로 옮겨 작은 구간을 정렬한 값과 비교한다. [연습문제](03-advanced-data-structures/wavelet-tree/problems.md) |
| 여러 수의 부분집합 XOR 최댓값 | [비트 연산](../lv1-elementary/09-bit-manipulation/bitwise-operators/) → [XOR 선형 기저](03-advanced-data-structures/xor-basis/) | 13709번은 선택할 원소 수가 자유롭다. 작은 배열의 부분집합 XOR를 모두 구해 가장 높은 비트부터 기저를 조합한 결과와 대조한다. [연습문제](03-advanced-data-structures/xor-basis/problems.md) |
| 사람과 일의 비용 있는 배정 | [이분 매칭](../lv3-advanced/03-graph-advanced/bipartite-matching/)과 [디닉](../lv3-advanced/03-graph-advanced/dinic/) → [최소 비용 최대 유량](04-flow-matching/min-cost-max-flow/) → [헝가리안](04-flow-matching/hungarian-algorithm/) | 14216번은 비용 행렬의 한 행·한 열을 한 번씩 선택한다. 11408번은 허용된 간선만 남긴 뒤 최대 배정 수와 그때의 최소 비용을 모두 출력한다. [연습문제](04-flow-matching/hungarian-algorithm/problems.md) |
| 최소·최대 운송량과 공급·수요 맞추기 | [디닉](../lv3-advanced/03-graph-advanced/dinic/) → [하한과 상한이 있는 순환 유량](04-flow-matching/bounded-circulation/) | 20135번은 입력 순서대로 통로별 유량을 복원해야 한다. 작은 예제에서는 각 간선의 범위와 정점별 순유출을 직접 확인한다. [연습문제](04-flow-matching/bounded-circulation/problems.md) |
| 두 볼록 도형에서 점을 하나씩 골라 더한 도형의 경계 | [외적](../lv3-advanced/04-geometry/ccw/)과 [볼록 껍질](../lv3-advanced/04-geometry/convex-hull/) → [민코프스키 합](07-geometry/minkowski-sum/) | 2244번에서는 반시계 순서로 경계를 출력한다. 두 다각형에 같은 방향의 변이 있으면 두 변을 한꺼번에 처리해 중간점을 제외한다. [연습문제](07-geometry/minkowski-sum/problems.md) |
| 합성곱과 정수론 | [빠른 거듭제곱](../lv2-intermediate/05-divide-and-conquer/fast-exponentiation/)과 [모듈러 역원](../lv2-intermediate/06-number-theory/modular-inverse/) → [FFT·NTT](01-number-theory/fft-ntt/). 큰 수의 인수분해는 [밀러–라빈](01-number-theory/miller-rabin/) → [폴라드 로](01-number-theory/pollard-rho/) | 1067번에서는 한 수열을 뒤집고 다른 수열을 두 번 이어 순환 이동과 계수 인덱스를 맞춘다. 4149번에서는 인수를 중복도만큼 오름차순으로 출력한다. [합성곱 연습](01-number-theory/fft-ntt/problems.md) · [인수분해 연습](01-number-theory/pollard-rho/problems.md) |
| 부분 문자열의 수와 빈도 | [트라이](../lv2-intermediate/07-strings/trie/)와 [접미사 배열·LCP](../lv3-advanced/05-strings-advanced/suffix-array-lcp/) → [접미사 자동자](05-strings/suffix-automaton/) | 11479번에서는 각 상태가 새로 대표하는 길이 수를 더한다. 1605번에서는 등장 횟수를 접미 링크를 따라 전파한 뒤 두 번 이상 나타난 상태의 최대 길이를 찾는다. [연습문제](05-strings/suffix-automaton/problems.md) |
| 모든 마스크의 부분집합 빈도 합 | [비트마스크 DP](../lv2-intermediate/04-dynamic-programming/bitmask-dp/) → [부분집합 제타 변환과 SOS DP](06-misc/subset-zeta-transform/) | 18719번은 이항 계수의 홀짝을 이진수의 포함 관계로 바꾼다. 입력값이 같아도 서로 다른 위치에서 뽑은 순서쌍은 따로 세어야 한다. [연습문제](06-misc/subset-zeta-transform/problems.md) |
| 회문마다 길이와 등장 횟수 구하기 | [매내처](../lv3-advanced/05-strings-advanced/manacher/) → [회문 트리](05-strings/palindromic-tree/) | 10066번은 같은 회문이 겹쳐서 등장한 횟수도 센다. 긴 접미 회문에서 짧은 접미 회문으로 횟수를 전파한 뒤 길이와 빈도의 곱을 비교한다. [연습문제](05-strings/palindromic-tree/problems.md) |

Python으로 풀 때는 같은 점근 복잡도에서도 자료의 모양과 연산 종류에 따라 비용이 달라집니다. 단원에 기록된 측정에서 완전 이분 배정 300×300은 유량 풀이로 6.77초, 헝가리안으로 0.28초였습니다. 자신이 고른 문제에서 희소·조밀 여부, 가능한 배정 수, 메모리 한도를 확인하고 비슷한 크기로 재어 보세요. [배정 측정표](04-flow-matching/min-cost-max-flow/) · [Lv4 선택 복습](../docs/reference-guide.md#lv4-선택-복습)

## 개념 목록

<!-- INDEX:START -->
### [정수론 심화 (Advanced Number Theory)](01-number-theory/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [밀러-라빈 소수 판정법 (Miller–Rabin Primality Test)](01-number-theory/miller-rabin/) | `done` | O(k log³ n) | [fermat-little-theorem](../lv2-intermediate/06-number-theory/fermat-little-theorem/), [fast-exponentiation](../lv2-intermediate/05-divide-and-conquer/fast-exponentiation/) |
| [폴라드 로 (Pollard's rho)](01-number-theory/pollard-rho/) | `done` | 기대 O(n^(1/4)) (약수 하나) | [miller-rabin](01-number-theory/miller-rabin/), [euclidean-algorithm](../lv1-elementary/06-number-theory/euclidean-algorithm/) |
| [FFT / NTT (고속 푸리에 변환, 수론 변환)](01-number-theory/fft-ntt/) | `done` | O(n log n) | [fast-exponentiation](../lv2-intermediate/05-divide-and-conquer/fast-exponentiation/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/), [divide-and-conquer](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/) |
| [뫼비우스 반전 (Möbius Inversion)](01-number-theory/mobius-inversion/) | `done` | 체 O(n), 변환 O(n log n), 서로소 쌍 O(√n) (메르텐스 표가 있을 때) | [euler-phi](../lv2-intermediate/06-number-theory/euler-phi/), [sieve-of-eratosthenes](../lv1-elementary/06-number-theory/sieve-of-eratosthenes/), [divisor-sieve](../lv1-elementary/06-number-theory/divisor-sieve/) |
| [뤼카 정리와 이항 계수의 일반화 (Lucas' Theorem)](01-number-theory/lucas-theorem/) | `done` | 소수 p: O(p + log_p n), 합성수 m: 소인수 p^e 마다 O(p^e + log n) | [ncr-mod](../lv2-intermediate/06-number-theory/ncr-mod/), [chinese-remainder-theorem](../lv3-advanced/02-number-theory/chinese-remainder-theorem/), [fermat-little-theorem](../lv2-intermediate/06-number-theory/fermat-little-theorem/) |
| [번사이드 보조정리 (Burnside's Lemma)](01-number-theory/burnside-lemma/) | `done` | 군의 원소 수 \|G\| × 자리 수 n (필요하면 약수만 O(d(n))) | [euler-phi](../lv2-intermediate/06-number-theory/euler-phi/), [permutations-and-combinations](../lv0-basics/03-brute-force/permutations-and-combinations/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/) |
| [이산 로그 (Baby-step Giant-step)](01-number-theory/discrete-logarithm/) | `done` | 기대 O(√m) 모듈러 연산 | [meet-in-the-middle](../lv3-advanced/06-query-techniques/meet-in-the-middle/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/) |
| [원시근과 단위근](01-number-theory/primitive-root/) | `done` | 인수분해 및 소수 판정 이후 O(C·ω(p−1)·log p) 모듈러 연산 | [euler-phi](../lv2-intermediate/06-number-theory/euler-phi/), [pollard-rho](01-number-theory/pollard-rho/) |
| [디리클레 쌍곡선 방법](01-number-theory/dirichlet-hyperbola/) | `done` | O(√N) | [divisor-sieve](../lv1-elementary/06-number-theory/divisor-sieve/) |
| [톤넬리–섕크스](01-number-theory/tonelli-shanks/) | `done` | O((z+log p) log p) 모듈러 곱 | [fermat-little-theorem](../lv2-intermediate/06-number-theory/fermat-little-theorem/), [primitive-root](01-number-theory/primitive-root/) |
| [폴리그–헬먼 이산 로그](01-number-theory/pohlig-hellman/) | `done` | 시행 나눗셈 O(√p), 이후 O(Σ(q+e log p)) 모듈러 곱 | [primitive-root](01-number-theory/primitive-root/), [discrete-logarithm](01-number-theory/discrete-logarithm/), [chinese-remainder-theorem](../lv3-advanced/02-number-theory/chinese-remainder-theorem/) |
| [월시–하다마르 변환과 XOR 합성곱](01-number-theory/walsh-hadamard/) | `done` | O(N log N) | [subset-zeta-transform](06-misc/subset-zeta-transform/) |
| [소수 법 가우스 소거](01-number-theory/modular-elimination/) | `done` | O(mn min(m,n)+n log p) | [gaussian-elimination](../lv3-advanced/02-number-theory/gaussian-elimination/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/) |

### [트리 분해 (Tree Decomposition)](02-tree-decomposition/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [헤비-라이트 분할 (Heavy-Light Decomposition, HLD)](02-tree-decomposition/heavy-light-decomposition/) | `done` | 전처리 O(n), 경로 질의 O(log² n) (구간 트리 사용 시), LCA O(log n) | [segment-tree](../lv3-advanced/01-range-query-structures/segment-tree/), [lazy-propagation](../lv3-advanced/01-range-query-structures/lazy-propagation/), [fenwick-tree](../lv3-advanced/01-range-query-structures/fenwick-tree/), [lca](../lv3-advanced/03-graph-advanced/lca/), [tree-dp](../lv2-intermediate/03-trees/tree-dp/) |
| [센트로이드 분해 (Centroid Decomposition)](02-tree-decomposition/centroid-decomposition/) | `done` | 분해 O(n log n), 거리 기반 쌍 세기 O(n log² n) (정렬) 또는 O(n log n) (해시), 질의·갱신 O(log n) | [tree-dp](../lv2-intermediate/03-trees/tree-dp/), [dfs](../lv1-elementary/05-graph-basics/dfs/), [bfs](../lv1-elementary/05-graph-basics/bfs/), [divide-and-conquer](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/), [two-pointers](../lv1-elementary/04-range-techniques/two-pointers/) |
| [DSU on Tree와 빈도 바구니](02-tree-decomposition/dsu-on-tree/) | `done` | 기대 O(n log(n+1)) | [small-to-large](../lv3-advanced/03-graph-advanced/small-to-large/), [subtree-flattening](../lv3-advanced/03-graph-advanced/subtree-flattening/) |
| [가상 트리와 거리 합](02-tree-decomposition/virtual-tree/) | `done` | 전처리 O(n log n), 질의 O(k log n) | [lca](../lv3-advanced/03-graph-advanced/lca/), [subtree-flattening](../lv3-advanced/03-graph-advanced/subtree-flattening/) |

### [고급 자료구조 (Advanced Data Structures)](03-advanced-data-structures/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [퍼시스턴트 세그먼트 트리 (Persistent Segment Tree)](03-advanced-data-structures/persistent-segment-tree/) | `done` | 갱신 O(log n), 질의 O(log n), 구간 k 번째 O(log n) | [segment-tree](../lv3-advanced/01-range-query-structures/segment-tree/), [coordinate-compression](../lv2-intermediate/08-search-techniques/coordinate-compression/), [prefix-sum](../lv1-elementary/04-range-techniques/prefix-sum/) |
| [머지 소트 트리 (Merge Sort Tree)](03-advanced-data-structures/merge-sort-tree/) | `done` | 준비 O(n log n), 질의 O(log² n), 갱신 O(n) (C 속도의 리스트 이동), 구간 k 번째 O(log³ n) | [segment-tree](../lv3-advanced/01-range-query-structures/segment-tree/), [binary-search](../lv1-elementary/03-binary-search/binary-search/), [lower-upper-bound](../lv1-elementary/03-binary-search/lower-upper-bound/), [sort-with-key](../lv1-elementary/02-sorting/sort-with-key/) |
| [웨이블릿 트리 (Wavelet Tree) / 웨이블릿 행렬 (Wavelet Matrix)](03-advanced-data-structures/wavelet-tree/) | `done` | 준비 O(n log σ), 질의 O(log σ) (σ = 서로 다른 값의 수) | [coordinate-compression](../lv2-intermediate/08-search-techniques/coordinate-compression/), [prefix-sum](../lv1-elementary/04-range-techniques/prefix-sum/), [bitwise-operators](../lv1-elementary/09-bit-manipulation/bitwise-operators/) |
| [리 차오 트리 심화 (Li Chao Tree: 선분·되돌리기·오프라인)](03-advanced-data-structures/li-chao-tree/) | `done` | 직선 추가·질의 O(log C), 선분 추가 O(log² C), 시간 구간이 있는 오프라인 O((L+Q) log Q log C) | [convex-hull-trick](../lv3-advanced/07-dp-advanced/convex-hull-trick/), [segment-tree](../lv3-advanced/01-range-query-structures/segment-tree/), [divide-and-conquer](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/) |
| [트립 (Treap)](03-advanced-data-structures/treap/) | `done` | split / merge / 삽입 / 삭제 / 구간 연산 기대 O(log n) | [binary-search-tree](../lv2-intermediate/03-trees/binary-search-tree/), [lazy-propagation](../lv3-advanced/01-range-query-structures/lazy-propagation/), [divide-and-conquer](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/) |
| [스플레이 트리 (Splay Tree)](03-advanced-data-structures/splay-tree/) | `done` | 분할 상환 O(log n) (한 번의 연산은 O(n)일 수 있다) | [binary-search-tree](../lv2-intermediate/03-trees/binary-search-tree/), [lazy-propagation](../lv3-advanced/01-range-query-structures/lazy-propagation/) |
| [병렬 이분 탐색 (Parallel Binary Search)](03-advanced-data-structures/parallel-binary-search/) | `done` | O(m log m + (n + m + q) α(n) log(w+2)) | [parametric-search](../lv2-intermediate/08-search-techniques/parametric-search/), [union-find](../lv2-intermediate/02-graph-algorithms/union-find/) |
| [XOR 선형 기저 (XOR Linear Basis)](03-advanced-data-structures/xor-basis/) | `done` | 삽입·표현 복원·최댓값 질의 각각 O(B)번의 비트 연산 | [bitwise-operators](../lv1-elementary/09-bit-manipulation/bitwise-operators/), [bitmask](../lv1-elementary/09-bit-manipulation/bitmask/) |
| [2차원 세그먼트 트리](03-advanced-data-structures/segment-tree-2d/) | `done` | 구축 O(HW), 연산 O(log(H+1)·log(W+1)) | [segment-tree](../lv3-advanced/01-range-query-structures/segment-tree/), [two-dimensional-prefix-sum](../lv1-elementary/04-range-techniques/two-dimensional-prefix-sum/) |
| [세그먼트 트리 비츠](03-advanced-data-structures/segment-tree-beats/) | `done` | O((n+Q) log(n+1)) 총계 | [lazy-propagation](../lv3-advanced/01-range-query-structures/lazy-propagation/) |
| [동적 세그먼트 트리 병합](03-advanced-data-structures/segment-tree-merge/) | `done` | O(n log(n+1)) | [sparse-segment-tree](../lv3-advanced/01-range-query-structures/sparse-segment-tree/), [tree-dp](../lv2-intermediate/03-trees/tree-dp/) |

### [흐름과 매칭 심화 (Flow & Matching)](04-flow-matching/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [하한·상한과 수급이 있는 순환 유량 (Bounded Circulation)](04-flow-matching/bounded-circulation/) | `done` | O((V+2)²(E+V)) | [dinic](../lv3-advanced/03-graph-advanced/dinic/) |
| [최소 비용 최대 유량 (Min-Cost Max-Flow, MCMF)](04-flow-matching/min-cost-max-flow/) | `done` | O(F · E log V) (F = 증가 경로 횟수 ≤ 총 유량), SPFA는 O(F · VE) 최악 | [dinic](../lv3-advanced/03-graph-advanced/dinic/), [bellman-ford](../lv2-intermediate/01-shortest-path/bellman-ford/), [dijkstra](../lv2-intermediate/01-shortest-path/dijkstra/), [bipartite-matching](../lv3-advanced/03-graph-advanced/bipartite-matching/) |
| [헝가리안 알고리즘 (Hungarian Algorithm)](04-flow-matching/hungarian-algorithm/) | `done` | O(n² m) (n ≤ m, 행렬이 꽉 찬 경우), 정사각 O(n³) | [bipartite-matching](../lv3-advanced/03-graph-advanced/bipartite-matching/), [dijkstra](../lv2-intermediate/01-shortest-path/dijkstra/), [min-cost-max-flow](04-flow-matching/min-cost-max-flow/) |
| [존슨 알고리즘](04-flow-matching/johnson/) | `done` | O(V(V+E) log(E+2)) | [bellman-ford](../lv2-intermediate/01-shortest-path/bellman-ford/), [dijkstra](../lv2-intermediate/01-shortest-path/dijkstra/) |
| [최소 비용 순환 유량](04-flow-matching/min-cost-circulation/) | `done` | O(V(E+V)(F+C+1)) | [bounded-circulation](04-flow-matching/bounded-circulation/), [min-cost-max-flow](04-flow-matching/min-cost-max-flow/) |

### [문자열 심화 (Advanced Strings)](05-strings/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [접미사 자동자 (Suffix Automaton)](05-strings/suffix-automaton/) | `done` | 만들기 O(n) (알파벳 크기 상수), 부분 문자열 포함·횟수 질의 O(\|패턴\|) | [trie](../lv2-intermediate/07-strings/trie/), [kmp](../lv2-intermediate/07-strings/kmp/), [suffix-array-lcp](../lv3-advanced/05-strings-advanced/suffix-array-lcp/) |
| [회문 트리 (Eertree)](05-strings/palindromic-tree/) | `done` | 문자 n개 구축 기대 O(n), 전체 등장 횟수 집계 O(p) | [manacher](../lv3-advanced/05-strings-advanced/manacher/), [trie](../lv2-intermediate/07-strings/trie/) |
| [순환 문자열의 최소 표현](05-strings/minimum-rotation/) | `done` | O(n) | [string-basics](../lv0-basics/01-data-structures/string-basics/), [kmp](../lv2-intermediate/07-strings/kmp/) |
| [해시 충돌과 결정적 문자열 검증](05-strings/exact-hash-matching/) | `done` | O(n+m+cm) 최악, KMP 대안 O(n+m) | [rabin-karp](../lv2-intermediate/07-strings/rabin-karp/), [kmp](../lv2-intermediate/07-strings/kmp/) |

### [기타 고급 기법 (Misc)](06-misc/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [키타마사 (Kitamasa) — 선형 점화식의 n 번째 항](06-misc/kitamasa/) | `done` | O(k² log n) (k = 점화식의 차수), 행렬 거듭제곱은 O(k³ log n) | [matrix-exponentiation](../lv3-advanced/07-dp-advanced/matrix-exponentiation/), [fast-exponentiation](../lv2-intermediate/05-divide-and-conquer/fast-exponentiation/) |
| [스프라그-그런디 정리 (Sprague–Grundy Theorem)](06-misc/sprague-grundy/) | `done` | 그런디 표 O(n · 수의 개수) (뺄셈 게임), 8진 게임 O(n²), 합의 승패는 O(성분 수) | [bitwise-operators](../lv1-elementary/09-bit-manipulation/bitwise-operators/), [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/) |
| [에일리언 트릭 (Aliens trick, WQS 이분 탐색)](06-misc/aliens-trick/) | `done` | O(T · log C) (T = 벌점이 있는 완화 문제를 한 번 푸는 시간, C = 벌점의 탐색 범위) | [parametric-search](../lv2-intermediate/08-search-techniques/parametric-search/), [convex-hull-trick](../lv3-advanced/07-dp-advanced/convex-hull-trick/), [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/) |
| [반평면 교집합 (Half-Plane Intersection)](06-misc/half-plane-intersection/) | `done` | O(n log n) (각도 정렬이 지배), 정렬된 입력이면 O(n) | [ccw](../lv3-advanced/04-geometry/ccw/), [convex-hull](../lv3-advanced/04-geometry/convex-hull/), [segment-intersection](../lv3-advanced/04-geometry/segment-intersection/) |
| [Subset Zeta Transform (부분집합 제타 변환과 SOS DP)](06-misc/subset-zeta-transform/) | `done` | 변환·비트 합성곱 O(B·2^B), 빈도 집계 O(N) | [bitmask](../lv1-elementary/09-bit-manipulation/bitmask/), [bitmask-dp](../lv2-intermediate/04-dynamic-programming/bitmask-dp/), [lucas-theorem](01-number-theory/lucas-theorem/) |

### [볼록 기하와 공간 탐색](07-geometry/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [민코프스키 합 (Minkowski Sum)](07-geometry/minkowski-sum/) | `done` | 볼록 경계가 주어졌을 때 O(n+m) | [ccw](../lv3-advanced/04-geometry/ccw/), [convex-hull](../lv3-advanced/04-geometry/convex-hull/) |
| [KD 트리와 최근접점 탐색](07-geometry/kd-tree/) | `done` | 구축 O(N log² N), 질의 최악 O(N) | [closest-pair](../lv3-advanced/04-geometry/closest-pair/), [binary-search-tree](../lv2-intermediate/03-trees/binary-search-tree/) |
<!-- INDEX:END -->

전체 커리큘럼과 개념 사이의 선행 관계는 [ROADMAP](../ROADMAP.md)에서 볼 수 있습니다.
