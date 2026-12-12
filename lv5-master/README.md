---
level: 5
name: 마스터
tier: Ruby
summary: 링크-컷 트리, 블로섬, 다항식 연산 등 논문·대회 해설 수준의 최상위 알고리즘을 다룬다
---

# Lv5 · 마스터 (Ruby)

논문이나 대회 해설 수준의 알고리즘을 다루는 단계입니다. 모든 개념에 파이썬 참고 구현이 있고, 순진한 방법·전수 탐색·최적성 증명서와 비교하는 테스트로 정확성을 확인했습니다. 대회 제한 시간을 맞추기 어려운 주제가 많아서 각 단원에서 사용한 구현의 복잡도와 입력 조건을 확인하세요. 제한이 빡빡한 대회에서는 같은 알고리즘의 C++ 구현이 필요합니다.

- **학습 단계 표기**: Ruby. 특정 사이트의 문제 등급이 아니라 선수 지식과 구현 복잡도를 기준으로 읽습니다.
- **선수 지식**: Lv4 내용
- **이 레벨을 마치면**: 최상위 알고리즘의 핵심 아이디어와 적용 조건을 설명하고, 참고 구현을 읽고 검증할 수 있다

## 분야별로 골라 읽기

숲의 연결 성분을 집계하려면 [오일러 투어 트리](01-dynamic-trees/euler-tour-tree/), 일반 그래프에서 짝의 가치 합을 최대화하려면 [가중 블로섬](02-matching-matroid/weighted-blossom/), 평면의 이웃 관계를 만들려면 [델로네 삼각분할](05-geometry/delaunay-triangulation/)을 읽으세요.

그래프, 수열, 수론, 최적화 중 한 경로를 골라 작은 입력의 정답을 먼저 구해 보세요. 같은 단원 안에서도 BOJ가 요구하는 연산과 참고 프로그램의 출력 형식이 달라집니다.

| 분야 | 선수 지식과 선택할 단원 | 제출 전에 확인할 것 |
|---|---|---|
| 동적 트리와 트리 DP | [스플레이 트리](../lv4-expert/03-advanced-data-structures/splay-tree/)와 [헤비-라이트 분할](../lv4-expert/02-tree-decomposition/heavy-light-decomposition/) → [링크-컷 트리](01-dynamic-trees/link-cut-tree/). 트리 모양이 고정되고 정점 DP 값이 바뀌면 [정적 탑 트리](01-dynamic-trees/top-tree/) | 2927번은 정점 값 대입과 연결 여부에 따른 출력이 필요하다. 13513번에는 흰 정점 사이의 지름과 클러스터 경계까지의 거리를 새로 정의해야 한다. [링크-컷 문제](01-dynamic-trees/link-cut-tree/problems.md) · [탑 트리 문제](01-dynamic-trees/top-tree/problems.md) |
| 일반 그래프 매칭과 두 독립성 조건 | [이분 매칭](../lv3-advanced/03-graph-advanced/bipartite-matching/)에서 증가 경로를 복습한 뒤 홀수 사이클은 [블로섬](02-matching-matroid/blossom/), 두 종류의 제약은 [매트로이드 교집합](02-matching-matroid/matroid-intersection/) | 15737번은 매칭의 크기를 출력한다. 16046번은 삭제할 간선 집합을 선택하고, 색별로 남은 두 그래프의 연결 여부를 각각 검사해야 한다. [매칭 문제](02-matching-matroid/blossom/problems.md) · [교집합 문제](02-matching-matroid/matroid-intersection/problems.md) |
| 선형 점화식과 다항식 | [키타마사](../lv4-expert/06-misc/kitamasa/)와 [모듈러 역원](../lv2-intermediate/06-number-theory/modular-inverse/) → [벌레캠프–매시](03-algebra/berlekamp-massey/). 큰 차수의 급수 계산은 [FFT·NTT](../lv4-expert/01-number-theory/fft-ntt/) → [다항식 연산](03-algebra/polynomial-operations/) | 13716번은 가중 피보나치의 누적합으로 초기 항을 만든다. 26037번은 log(1+P)와 exp(P)−1 두 줄을 요구하므로 예제 실행부의 상수항과 항 수를 조정한다. [점화식 문제](03-algebra/berlekamp-massey/problems.md) · [급수 문제](03-algebra/polynomial-operations/problems.md) |
| 큰 범위의 곱셈적 함수 합 | [에라토스테네스의 체](../lv1-elementary/06-number-theory/sieve-of-eratosthenes/)와 [뫼비우스 반전](../lv4-expert/01-number-theory/mobius-inversion/) → [민-25 체](03-algebra/min-25-sieve/) | 30919번은 소수 개수 테이블로 답한다. 32240번은 서로소 쌍의 합을 곱셈적 함수의 합으로 바꾸고 소수 거듭제곱에서의 값을 지정한다. [연습문제](03-algebra/min-25-sieve/problems.md) |
| 시간에 따른 변화와 최적화 | [유니온 파인드](../lv2-intermediate/02-graph-algorithms/union-find/)와 [세그먼트 트리](../lv3-advanced/01-range-query-structures/segment-tree/) → [오프라인 동적 연결성](04-offline-dynamic/offline-dynamic-connectivity/). [우선순위 큐](../lv1-elementary/01-data-structures/priority-queue/)와 [DP](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/) → [기울기 트릭](04-offline-dynamic/slope-trick/) | 16911번은 각 간선의 추가 시점과 삭제 시점을 짝짓는다. 13323번은 증가 조건을 위치만큼 평행 이동해 비감소 조건으로 만들고 비용을 출력한다. [연결성 문제](04-offline-dynamic/offline-dynamic-connectivity/problems.md) · [기울기 문제](04-offline-dynamic/slope-trick/problems.md) |

같은 10만 번의 링크-컷 연산도 모양과 질의 종류에 따라 시간이 달라집니다. 단원의 기존 Python 측정에서 사슬의 고정 시작점 경로 합은 5.45초, 깊은 무작위 트리의 경로 합은 10.4초였습니다. 민-25 체의 소수 계수도 10¹⁰에서 2.05초, 10¹¹에서 11.5초였습니다. 입력 한도가 더 크다면 작은 서브태스크에서 모델과 출력을 검산하고 최대 입력에 가까운 시간·메모리를 별도로 재세요. [동적 트리 측정표](01-dynamic-trees/link-cut-tree/) · [소수 계수 측정표](03-algebra/min-25-sieve/) · [Lv5 선택 복습](../docs/reference-guide.md#lv5-선택-복습)

## 구현의 범위

[동적 탑 트리](01-dynamic-trees/dynamic-top-tree/)에서는 경로를 재결합할 때 가지별 지름을 갱신하는 원리를 다룹니다. 균형화가 없어 한 번에 최악 O(n)이 걸립니다. [Micali–Vazirani](02-matching-matroid/micali-vazirani/)는 최단 증가 경로 단계의 결과를 열거로 확인합니다. 큰 입력에서 일반 그래프 최대 매칭을 실험할 때는 [블로섬 구현](02-matching-matroid/blossom/solution.py)을 사용하세요. [매트로이드 패리티](02-matching-matroid/matroid-parity/)는 소수체에서 난수를 쓰므로 시행에 따라 크기를 과소평가할 수 있습니다.

## 개념 목록

<!-- INDEX:START -->
### [동적 트리 (Dynamic Trees)](01-dynamic-trees/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [링크-컷 트리 (Link-Cut Tree)](01-dynamic-trees/link-cut-tree/) | `done` | 분할 상환 O(log n) (access, link, cut, 경로 질의 모두) | [splay-tree](../lv4-expert/03-advanced-data-structures/splay-tree/), [heavy-light-decomposition](../lv4-expert/02-tree-decomposition/heavy-light-decomposition/), [lca](../lv3-advanced/03-graph-advanced/lca/) |
| [탑 트리 (Top Tree) — 정적 탑 트리](01-dynamic-trees/top-tree/) | `done` | 구성 O(n), 정점 값 갱신 O(log n) (클러스터 트리의 깊이) | [heavy-light-decomposition](../lv4-expert/02-tree-decomposition/heavy-light-decomposition/), [link-cut-tree](01-dynamic-trees/link-cut-tree/), [tree-dp](../lv2-intermediate/03-trees/tree-dp/) |
| [오일러 투어 트리 (Euler Tour Tree)](01-dynamic-trees/euler-tour-tree/) | `done` | 연산당 기대 O(log N) | [treap](../lv4-expert/03-advanced-data-structures/treap/), [subtree-flattening](../lv3-advanced/03-graph-advanced/subtree-flattening/) |
| [동적 탑 트리와 연결 성분의 지름](01-dynamic-trees/dynamic-top-tree/) | `done` | 연산당 최악 O(n) | [top-tree](01-dynamic-trees/top-tree/), [link-cut-tree](01-dynamic-trees/link-cut-tree/) |

### [매칭과 매트로이드 (Matching & Matroids)](02-matching-matroid/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [블로섬 알고리즘 (Blossom Algorithm, Edmonds)](02-matching-matroid/blossom/) | `done` | O(V³) (정점마다 증가 경로 탐색 한 번, 탐색 하나가 O(V² + E)) | [bipartite-matching](../lv3-advanced/03-graph-advanced/bipartite-matching/), [bfs](../lv1-elementary/05-graph-basics/bfs/) |
| [매트로이드 교집합 (Matroid Intersection)](02-matching-matroid/matroid-intersection/) | `done` | 증가마다 O(r·n) 번의 독립성 오라클 호출 (r: 답의 크기), 전체 O(r²·n) 호출 | [bipartite-matching](../lv3-advanced/03-graph-advanced/bipartite-matching/), [bellman-ford](../lv2-intermediate/01-shortest-path/bellman-ford/), [union-find](../lv2-intermediate/02-graph-algorithms/union-find/) |
| [가중 일반 매칭과 원시-쌍대 블로섬](02-matching-matroid/weighted-blossom/) | `done` | O(V²(E+V)) | [blossom](02-matching-matroid/blossom/), [hungarian-algorithm](../lv4-expert/04-flow-matching/hungarian-algorithm/) |
| [선형 매트로이드 패리티](02-matching-matroid/matroid-parity/) | `done` | 시행당 O(md²+d³) | [matroid-intersection](02-matching-matroid/matroid-intersection/), [modular-elimination](../lv4-expert/01-number-theory/modular-elimination/) |
| [Micali–Vazirani의 최단 증가 경로 단계](02-matching-matroid/micali-vazirani/) | `done` | 학습용 열거 O(n!²·n³) | [blossom](02-matching-matroid/blossom/), [bipartite-matching](../lv3-advanced/03-graph-advanced/bipartite-matching/) |

### [대수와 수열 (Algebra & Sequences)](03-algebra/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [벌레캠프–매시 (Berlekamp–Massey)](03-algebra/berlekamp-massey/) | `done` | O(n²) (n: 항의 개수), n 번째 항은 O(L² log k) | [kitamasa](../lv4-expert/06-misc/kitamasa/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/), [matrix-exponentiation](../lv3-advanced/07-dp-advanced/matrix-exponentiation/) |
| [다항식 연산 (Polynomial Operations)](03-algebra/polynomial-operations/) | `done` | 곱셈 M(n) 이면 역수·로그·지수·거듭제곱·제곱근·나눗셈 O(M(n)), 다점 계산·보간 O(M(n) log n) | [fft-ntt](../lv4-expert/01-number-theory/fft-ntt/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/), [kitamasa](../lv4-expert/06-misc/kitamasa/) |
| [민-25 체 (Min_25 Sieve)](03-algebra/min-25-sieve/) | `done` | O(n^{3/4}) (소수 테이블) + 재귀 (경험적으로 n^{3/4}/log n 부근), 메모리 O(√n) | [sieve-of-eratosthenes](../lv1-elementary/06-number-theory/sieve-of-eratosthenes/), [euler-phi](../lv2-intermediate/06-number-theory/euler-phi/), [mobius-inversion](../lv4-expert/01-number-theory/mobius-inversion/) |
| [파워풀 수 체](03-algebra/powerful-sieve/) | `done` | 체 O(√N log log N)와 방문 후보 비용 | [min-25-sieve](03-algebra/min-25-sieve/), [dirichlet-hyperbola](../lv4-expert/01-number-theory/dirichlet-hyperbola/) |
| [다항식 합성과 블록 분할](03-algebra/polynomial-composition/) | `done` | O(√n M(n)+n²) | [polynomial-operations](03-algebra/polynomial-operations/) |
| [라그랑주 역전과 합성 역함수](03-algebra/lagrange-inversion/) | `done` | O(n² log n) | [polynomial-composition](03-algebra/polynomial-composition/), [modular-inverse](../lv2-intermediate/06-number-theory/modular-inverse/) |

### [오프라인과 동적 최적화 (Offline & Dynamic Optimization)](04-offline-dynamic/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [오프라인 동적 연결성 (Offline Dynamic Connectivity)](04-offline-dynamic/offline-dynamic-connectivity/) | `done` | O((T + E) log T · log n) (T: 연산 수, E: 간선 구간 수) | [union-find](../lv2-intermediate/02-graph-algorithms/union-find/), [segment-tree](../lv3-advanced/01-range-query-structures/segment-tree/), [divide-and-conquer](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/) |
| [기울기 트릭 (Slope Trick)](04-offline-dynamic/slope-trick/) | `done` | 연산마다 O(log n), 함수 평가는 O(n) | [priority-queue](../lv1-elementary/01-data-structures/priority-queue/), [dynamic-programming](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/), [convex-hull-trick](../lv3-advanced/07-dp-advanced/convex-hull-trick/) |
| [SMAWK와 완전 단조 행렬](04-offline-dynamic/smawk/) | `done` | O(R+C) 조회 | [divide-and-conquer-optimization](../lv3-advanced/07-dp-advanced/divide-and-conquer-optimization/) |

### [평면 분할과 이웃 관계](05-geometry/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [델로네 삼각분할 (Bowyer–Watson)](05-geometry/delaunay-triangulation/) | `done` | O(N²) 기하 판정 | [ccw](../lv3-advanced/04-geometry/ccw/), [convex-hull](../lv3-advanced/04-geometry/convex-hull/) |
| [보로노이 다이어그램과 영역 절단](05-geometry/voronoi/) | `done` | 단순 절단 O(n³) | [half-plane-intersection](../lv4-expert/06-misc/half-plane-intersection/), [delaunay-triangulation](05-geometry/delaunay-triangulation/) |
| [삽입·삭제가 있는 동적 볼록 껍질](05-geometry/dynamic-convex-hull/) | `done` | 준비 O(Q log Q), 갱신 O(√Q), 질의 O(√Q log Q) | [convex-hull](../lv3-advanced/04-geometry/convex-hull/), [sqrt-decomposition](../lv3-advanced/06-query-techniques/sqrt-decomposition/) |

### [문자열 인덱스](06-strings/)

| 개념 | 상태 | 시간 복잡도 | 선행 개념 |
|---|---|---|---|
| [접미사 트리의 간선 압축](06-strings/suffix-tree/) | `done` | 구축 O(n log² n), 이후 순회 O(n) | [suffix-array-lcp](../lv3-advanced/05-strings-advanced/suffix-array-lcp/) |
<!-- INDEX:END -->

전체 커리큘럼과 개념 사이의 선행 관계는 [ROADMAP](../ROADMAP.md)에서 볼 수 있습니다.
