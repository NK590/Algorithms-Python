# 문제 신호 → 알고리즘 가이드

PS에서 어려운 부분은 구현보다 **"이 문제는 어떤 알고리즘으로 푸는 문제인가"를 알아보는 것**입니다. 문제 조건에 나오는 신호로 후보를 떠올려 보세요. 모든 항목은 이 저장소의 개념 문서로 연결됩니다. 어느 수준의 도구까지 필요한지는 개념 앞의 레벨(Lv0~Lv5)로 가늠할 수 있습니다.

## 풀기 전에

1. **입력 크기**를 보고 허용되는 복잡도를 가늠합니다. → [복잡도 치트시트](complexity-cheatsheet.md)
2. 작은 예제를 **손으로** 풀어 보고, 그 과정을 일반화할 수 있는지 봅니다.
3. 느리더라도 맞는 풀이(브루트 포스)를 먼저 떠올립니다. 나중에 최적화한 풀이를 검증하는 기준이 됩니다.
4. 경계 조건을 확인합니다. N = 1, 빈 입력, 최댓값, 음수, 중복, 이미 정렬된 입력.

## 조건을 바꿔 고르는 여섯 가지 연습

먼저 링크의 문제를 읽고 **입력 조건 하나**, **유지해야 할 정보**, **틀리는 가장 작은 예**를 적습니다. 두 문제에 같은 풀이를 적용해도 되는지 판단한 뒤 각 해설을 여세요. 각 단원의 6절에도 직접 풀 수 있는 반례 실험이 있습니다.

### 1. 가장 적게 이동하기

[2178 미로 탐색](https://acmicpc.net/problem/2178) · [1261 알고스팟](https://acmicpc.net/problem/1261) · [1753 최단경로](https://acmicpc.net/problem/1753)

<details>
<summary>이동 횟수와 비용 중 무엇을 최소화하는가?</summary>

- 모든 한 걸음의 가격이 같으면 [BFS](../lv1-elementary/05-graph-basics/bfs/)가 거리 순서로 방문합니다. 2178번에서 출발 칸도 센다는 점을 확인하세요.
- 벽을 부술 때만 1을 지불한다면 무료 세 걸음이 유료 한 걸음보다 쌉니다. [0-1 BFS](../lv2-intermediate/01-shortest-path/zero-one-bfs/)에서 0은 덱 앞, 1은 뒤로 넣고 거리 개선을 허용합니다.
- 임의의 음이 아닌 비용에서는 [다익스트라](../lv2-intermediate/01-shortest-path/dijkstra/)로 가장 작은 잠정 거리를 꺼냅니다. 음수 간선이 있다면 [벨만–포드](../lv2-intermediate/01-shortest-path/bellman-ford/)의 적용 조건과 비용을 살펴보세요.

</details>

### 2. 겹치지 않는 일정

[1931 회의실 배정](https://acmicpc.net/problem/1931) · [19623 회의실 배정 4](https://acmicpc.net/problem/19623)

<details>
<summary>가장 먼저 끝나는 회의로 바꿔도 목표값이 유지되는가?</summary>

회의 수만 세면 최적 일정의 첫 회의를 가장 빨리 끝나는 회의로 교환해도 뒤의 회의가 사라지지 않습니다. [그리디](../lv1-elementary/07-algorithm-paradigms/greedy/)의 근거입니다. 길이가 0일 수 있는 경우 종료 시각이 같으면 시작 시각도 오름차순으로 둡니다.

참석자 수가 중요하면 [0,1), [1,2)에 각각 2명, [0,2)에 5명인 예에서 교환이 손해입니다. [가중 구간 선택 DP](../lv2-intermediate/09-problem-construction/weighted-interval-scheduling/)에서 이번 회의를 뺀 값과 마지막 호환 일정까지의 최적값에 이번 가치를 더한 값을 비교합니다.

</details>

### 3. 합이 정확히 K인 연속 구간

[2003 수들의 합 2](https://acmicpc.net/problem/2003) · [2015 수들의 합 4](https://acmicpc.net/problem/2015)

<details>
<summary>오른쪽을 늘렸을 때 합이 항상 증가하는가?</summary>

양수만 있으면 [투 포인터](../lv1-elementary/04-range-techniques/two-pointers/)에서 한쪽 끝을 되돌릴 필요가 없습니다. [3, −2]에서는 목표 1을 넘었다고 3을 버리는 순간 합 1인 전체 구간을 놓칩니다.

[누적 합](../lv1-elementary/04-range-techniques/prefix-sum/) P를 쓸 때는 각 오른쪽 끝 r에서 이전에 나온 P[r]−K의 **빈도**를 더합니다. 시작 전에 빈 누적 합 0을 한 번 등록하고 현재 P[r]은 조회 뒤에 넣습니다. K=0, 수열 [0,0]에서 길이 1 두 개와 길이 2 하나가 나오는지 확인하세요.

</details>

### 4. 점 갱신과 구간 조회

[2042 구간 합 구하기](https://acmicpc.net/problem/2042) · [14438 수열과 쿼리 17](https://acmicpc.net/problem/14438)

<details>
<summary>접두 결과 두 개로 중간 구간을 복원할 수 있는가?</summary>

합은 두 접두 합의 차이입니다. 대입을 새 값과 이전 값의 차이로 바꾸면 [펜윅 트리](../lv3-advanced/01-range-query-structures/fenwick-tree/)로 충분합니다. 하지만 [1,5]와 [1,9]의 접두 최솟값은 모두 1,1이어도 두 번째 칸의 값이 다릅니다.

점 대입과 임의 구간 최솟값에는 [세그먼트 트리](../lv3-advanced/01-range-query-structures/segment-tree/)의 서로 겹치지 않는 조각을 씁니다. 최소값이 커지는 갱신까지 검산하세요. 두 방식 모두 이 조건에서 해당 연산을 로그 시간에 처리합니다.

</details>

### 5. 직선의 최솟값 또는 최댓값

[13263 나무 자르기](https://acmicpc.net/problem/13263) · [12795 반평면 땅따먹기](https://acmicpc.net/problem/12795)

<details>
<summary>기울기와 질의 좌표의 순서가 각각 보장되는가?</summary>

[CHT](../lv3-advanced/07-dp-advanced/convex-hull-trick/)에서 기울기가 단조이면 교점 순서를 유지할 수 있습니다. 질의까지 알맞은 방향으로 단조이면 최적 직선의 위치를 한쪽으로만 움직입니다. 질의만 뒤섞이면 껍질을 보존하고 이진 탐색합니다.

최솟값을 구할 때 x와 −x 중 질의 1에서 진 x가 질의 −1에서는 이깁니다. 직선을 영구히 버릴 수 없습니다. 삽입 기울기도 임의 순서라면 [리차오 트리](../lv4-expert/03-advanced-data-structures/li-chao-tree/)의 좌표 구간을 정하고 중앙과 양 끝의 우열을 비교합니다. 12795번에서는 최댓값 방향을 선택합니다.

</details>

### 6. 정적 구간 질의의 순서

[13537 수열과 쿼리 1](https://acmicpc.net/problem/13537) · [8462 배열의 힘](https://acmicpc.net/problem/8462) · [13544 수열과 쿼리 3](https://acmicpc.net/problem/13544)

<details>
<summary>한 기준으로 원소를 켤 수 있는가? 끝점 이동이 필요한가?</summary>

13537번은 k가 낮아질 때 새로 자격을 얻은 원소만 켭니다. [정렬 쿼리와 펜윅 트리](../lv3-advanced/06-query-techniques/offline-sorting-queries/)에서 위치마다 한 번만 갱신합니다.

8462번은 구간 내 등장 횟수 c에 따라 값 v의 기여가 c²v입니다. 원소 하나를 넣으면 (2c+1)v가 늘고 하나를 빼면 (2c−1)v가 줄어듭니다. [Mo 알고리즘](../lv3-advanced/06-query-techniques/mos-algorithm/)으로 두 끝점 이동량을 줄일 수 있습니다.

13544번은 다음 질의가 이전 답에 의존합니다. 두 오프라인 방식의 전제가 깨지므로 [머지 소트 트리](../lv4-expert/03-advanced-data-structures/merge-sort-tree/)처럼 원래 순서로 답하는 구조를 선택하세요.

</details>

## 신호별 후보

### 탐색 / 완전 탐색

| 문제의 신호 | 후보 |
|---|---|
| N이 작다 (N ≤ 10~20), 모든 경우를 확인해도 된다 | [브루트 포스](../lv0-basics/03-brute-force/brute-force/), [백트래킹](../lv1-elementary/07-algorithm-paradigms/backtracking/), [비트마스크](../lv1-elementary/09-bit-manipulation/bitmask/) |
| N ≤ 40이라 2^N은 크지만 2^(N/2)은 된다 | [중간에서 만나기](../lv3-advanced/06-query-techniques/meet-in-the-middle/) |
| 정렬된 데이터에서 값을 찾는다 | [이분 탐색](../lv1-elementary/03-binary-search/binary-search/), [lower/upper bound](../lv1-elementary/03-binary-search/lower-upper-bound/) |
| "조건을 만족하는 최솟값/최댓값"이고 답을 정하면 가능한지 판정할 수 있다 | [매개변수 탐색](../lv2-intermediate/08-search-techniques/parametric-search/) |
| 연속인 단조 함수의 근을 허용 오차 안에서 찾거나, 한 번 내려갔다 올라오는 함수의 최솟값을 찾는다 | [수치 탐색과 오차](../lv2-intermediate/08-search-techniques/numerical-search/) |
| 격자·그래프에서 갈 수 있는지, 영역이 몇 개인지 | [DFS](../lv1-elementary/05-graph-basics/dfs/), [BFS](../lv1-elementary/05-graph-basics/bfs/), [연결 요소](../lv1-elementary/05-graph-basics/connected-components/) |
| 한 턴에 모든 칸에서 확산이나 이동이 일어나고 다음 턴에 다시 반복한다 | [격자의 동시 갱신](../lv1-elementary/05-graph-basics/synchronous-grid/) |
| 가중치 없는 그래프에서 최소 이동 횟수 | [BFS](../lv1-elementary/05-graph-basics/bfs/) |
| 여러 지점의 위험이 동시에 퍼지고 그 전에 탈출해야 한다 | [다중 시작점 BFS와 위험 확산](../lv1-elementary/05-graph-basics/multi-source-bfs/) |
| 이동 비용은 같고, 같은 칸에서도 가진 열쇠나 남은 벽 파괴 횟수에 따라 다음 이동이 달라진다 | [상태 공간 BFS](../lv2-intermediate/01-shortest-path/state-space-bfs/) |

### 그래프

| 문제의 신호 | 후보 |
|---|---|
| 최단 거리 / 최소 비용 경로 | [최단 경로 비교표](../lv2-intermediate/01-shortest-path/)에서 가중치 조건으로 선택 ([다익스트라](../lv2-intermediate/01-shortest-path/dijkstra/), [벨만-포드](../lv2-intermediate/01-shortest-path/bellman-ford/), [플로이드-워셜](../lv2-intermediate/01-shortest-path/floyd-warshall/)) |
| 가중치가 0 또는 1 | [0-1 BFS](../lv2-intermediate/01-shortest-path/zero-one-bfs/) |
| 가중치는 음이 아니며 같은 정점에서도 포장 횟수나 지금까지 만난 최저 단가에 따라 이후 비용이 달라진다 | [상태 확장 다익스트라](../lv3-advanced/03-graph-advanced/state-space-dijkstra/) |
| 같은 그룹인지 / 그룹 합치기 | [Union-Find](../lv2-intermediate/02-graph-algorithms/union-find/) |
| 집합을 반복해서 합친 뒤 서로 다른 색이나 실제 원소 목록을 유지한다 | [작은 집합을 큰 집합에 합치기](../lv3-advanced/03-graph-advanced/small-to-large/) |
| 두 원소의 값 차이가 차례로 주어지고, 연결된 두 원소 사이의 차이를 묻는다 | [가중 유니온 파인드](../lv3-advanced/03-graph-advanced/weighted-union-find/) |
| 작업의 선후 관계, 순서 정하기, 사이클 판정 | [위상 정렬](../lv2-intermediate/02-graph-algorithms/topological-sort/) |
| 각 정점에서 다음 정점이 하나로 정해져 있고, 순환에 든 정점이나 k번 이동한 위치를 묻는다 | [함수 그래프와 반복 합성](../lv2-intermediate/02-graph-algorithms/functional-graph/) |
| 모든 간선을 한 번씩 써서 경로를 만들어야 한다. 정점은 다시 방문할 수 있다 | [오일러 경로와 회로](../lv2-intermediate/02-graph-algorithms/eulerian-trail/) |
| 모든 정점을 최소 비용으로 연결 | [크루스칼](../lv2-intermediate/02-graph-algorithms/kruskal/), [프림](../lv2-intermediate/02-graph-algorithms/prim/) |
| 두 집합으로 나눌 수 있는가 (이분 그래프 판정) | [이분 그래프](../lv2-intermediate/02-graph-algorithms/bipartite-graph/) |
| 서로 갈 수 있는 정점끼리의 묶음 (방향 그래프) | [강한 연결 요소](../lv3-advanced/03-graph-advanced/scc/) |
| 변수의 참/거짓 제약 (`A 이거나 B`) | [2-SAT](../lv3-advanced/03-graph-advanced/two-sat/) |
| 없애면 그래프가 끊기는 정점/간선 | [단절점과 단절선](../lv3-advanced/03-graph-advanced/articulation-and-bridges/) |
| 네트워크의 최대 유량, 최소 컷 | [디닉](../lv3-advanced/03-graph-advanced/dinic/) |
| 통로마다 반드시 흘려야 하는 최소량과 용량이 있고, 정점마다 수급이 맞도록 각 통로의 유량을 정한다 | [하한과 상한이 있는 순환 유량](../lv4-expert/04-flow-matching/bounded-circulation/) |
| 비용이 있는 유량 / 비용이 있는 배정 | [최소 비용 최대 유량](../lv4-expert/04-flow-matching/min-cost-max-flow/), [헝가리안](../lv4-expert/04-flow-matching/hungarian-algorithm/) |
| 이분 그래프의 최대 짝짓기 | [이분 매칭](../lv3-advanced/03-graph-advanced/bipartite-matching/) |
| 이분이 아닌 그래프의 최대 짝짓기 | [블로섬](../lv5-master/02-matching-matroid/blossom/) |
| "사이클 없이" + "색마다 하나씩" 같은 두 가지 독립 제약 | [매트로이드 교집합](../lv5-master/02-matching-matroid/matroid-intersection/) |
| 간선이 추가·삭제되는 그래프의 연결성 (입력을 다 알고 있다) | [오프라인 동적 연결성](../lv5-master/04-offline-dynamic/offline-dynamic-connectivity/) |

### 트리

| 문제의 신호 | 후보 |
|---|---|
| 트리 순회, 부모·깊이·서브트리 | [트리](../lv1-elementary/05-graph-basics/tree/), [트리 순회](../lv1-elementary/05-graph-basics/tree-traversal/) |
| 서브트리별 값을 합쳐 답을 구한다 | [트리 DP](../lv2-intermediate/03-trees/tree-dp/) |
| 루트가 고정된 트리에서 한 정점의 모든 자손을 함께 갱신하거나 그 합을 반복해서 묻는다 | [서브트리 평탄화](../lv3-advanced/03-graph-advanced/subtree-flattening/) |
| 모든 정점을 한 번씩 루트로 삼아 같은 값을 구한다. 이웃으로 루트를 바꾸면 바뀌는 기여를 계산할 수 있다 | [리루팅](../lv2-intermediate/03-trees/rerooting/) |
| 가장 먼 두 정점 | [트리의 지름](../lv2-intermediate/03-trees/tree-diameter/) |
| 두 정점의 공통 조상, 경로의 정점 | [LCA](../lv3-advanced/03-graph-advanced/lca/) |
| 트리의 경로·서브트리에 갱신과 질의 | [HLD](../lv4-expert/02-tree-decomposition/heavy-light-decomposition/) |
| 트리에서 거리가 `k`인 쌍 세기 / 가장 가까운 표시된 정점 | [센트로이드 분해](../lv4-expert/02-tree-decomposition/centroid-decomposition/) |
| 트리의 간선이 바뀌며 경로 질의 | [링크-컷 트리](../lv5-master/01-dynamic-trees/link-cut-tree/) |
| 트리 모양은 고정이고 정점 값이 바뀌며 트리 DP 전체 값 | [탑 트리](../lv5-master/01-dynamic-trees/top-tree/) |

### 구간 / 자료구조

| 문제의 신호 | 후보 |
|---|---|
| 구간 합을 여러 번 묻는다 (값이 바뀌지 않는다) | [누적 합](../lv1-elementary/04-range-techniques/prefix-sum/), [2차원 누적 합](../lv1-elementary/04-range-techniques/two-dimensional-prefix-sum/) |
| 직사각형마다 일정한 값을 더하고, 갱신이 끝난 뒤 각 칸의 값이나 특정 횟수만큼 덮인 넓이를 묻는다 | [2차원 차분 배열](../lv1-elementary/04-range-techniques/two-dimensional-difference-array/) |
| 점 대입과 구간 합을 묻는다. 임의 대입 후 최솟값은 세그먼트 트리를 쓴다 | [세그먼트 트리](../lv3-advanced/01-range-query-structures/segment-tree/), [펜윅 트리](../lv3-advanced/01-range-query-structures/fenwick-tree/) |
| 구간 전체에 같은 값을 더하거나 바꾼다 | [느리게 갱신되는 세그먼트 트리](../lv3-advanced/01-range-query-structures/lazy-propagation/) |
| 값이 바뀌지 않는 배열의 구간 최솟값 | [희소 배열](../lv3-advanced/01-range-query-structures/sparse-table/) |
| 구간의 `k`번째 수 / 구간 안의 값 개수 | [웨이블릿 트리](../lv4-expert/03-advanced-data-structures/wavelet-tree/), [퍼시스턴트 세그먼트 트리](../lv4-expert/03-advanced-data-structures/persistent-segment-tree/), [머지 소트 트리](../lv4-expert/03-advanced-data-structures/merge-sort-tree/) |
| 구간 질의가 많고 구간 이동 비용이 작다 (오프라인) | [모스 알고리즘](../lv3-advanced/06-query-techniques/mos-algorithm/), [제곱근 분할](../lv3-advanced/06-query-techniques/sqrt-decomposition/) |
| 갱신 순서를 미리 알고 질의마다 조건을 처음 만족하는 시점을 찾는다. 한 번 참이 된 조건은 계속 참이다 | [병렬 이분 탐색](../lv4-expert/03-advanced-data-structures/parallel-binary-search/) |
| 수열의 중간 삽입·삭제·구간 뒤집기 | [트립](../lv4-expert/03-advanced-data-structures/treap/), [스플레이 트리](../lv4-expert/03-advanced-data-structures/splay-tree/) |
| 값의 범위가 크다 (좌표만 쓰인다) | [좌표 압축](../lv2-intermediate/08-search-techniques/coordinate-compression/) |
| 가장 최근에 넣은 것부터 처리 | [스택](../lv1-elementary/01-data-structures/stack/), [단조 스택](../lv2-intermediate/08-search-techniques/monotonic-stack/) |
| 먼저 들어온 것부터 처리 | [큐](../lv1-elementary/01-data-structures/queue/) |
| 양쪽 끝에서 넣고 빼야 한다 | [덱](../lv1-elementary/01-data-structures/deque/), [슬라이딩 윈도우](../lv2-intermediate/08-search-techniques/sliding-window/) |
| 가장 큰/작은 값을 반복해서 꺼낸다 | [우선순위 큐](../lv1-elementary/01-data-structures/priority-queue/) |
| 존재 여부·개수를 빠르게 확인 | [해시 테이블](../lv1-elementary/01-data-structures/hash-table/) |
| 연속 부분 배열에 조건이 있다 | [투 포인터](../lv1-elementary/04-range-techniques/two-pointers/), [슬라이딩 윈도우](../lv2-intermediate/08-search-techniques/sliding-window/) |
| 각 위치의 DP 값이 최근 D개 상태의 최댓값 또는 최솟값으로 정해진다 | [단조 덱 DP](../lv3-advanced/07-dp-advanced/monotone-deque-dp/) |
| 이벤트를 좌표 순서대로 훑는다 (구간 겹침, 선분) | [스위핑](../lv2-intermediate/08-search-techniques/sweeping/) |

### 최적화 패러다임 / DP

| 문제의 신호 | 후보 |
|---|---|
| 같은 부분 문제가 반복되고, 최댓값/최솟값/경우의 수를 묻는다 | [다이나믹 프로그래밍](../lv1-elementary/07-algorithm-paradigms/dynamic-programming/), [배낭 문제](../lv2-intermediate/04-dynamic-programming/knapsack/) |
| 매 순간 가장 좋아 보이는 선택이 전체 최적이 된다 (증명 필요) | [그리디](../lv1-elementary/07-algorithm-paradigms/greedy/) |
| 한 작업에 하루가 걸린다. 마감 안에 끝낸 작업의 보상 합을 최대로 만들고 싶다 | [마감시간과 보상 최적화](../lv2-intermediate/09-problem-construction/deadline-scheduling/) |
| 시작과 끝이 고정된 일정마다 보상이 다르고, 겹치지 않게 골라 보상 합을 최대화한다 | [가중 구간 스케줄링](../lv2-intermediate/09-problem-construction/weighted-interval-scheduling/) |
| 조건을 만족하는 문자열·순열 중 하나를 출력하고, 불가능하면 그 사실을 판정한다 | [구성 알고리즘](../lv2-intermediate/09-problem-construction/constructive-algorithms/) |
| 사전순 K번째 답을 묻고, 접두사를 고정했을 때 남은 답의 수를 계산할 수 있다 | [사전순 K번째 답 복원](../lv2-intermediate/04-dynamic-programming/lexicographic-unranking/) |
| 수열의 증가하는 부분, 두 문자열의 공통 부분 | [LIS](../lv2-intermediate/04-dynamic-programming/lis/), [LCS](../lv2-intermediate/04-dynamic-programming/lcs/) |
| 구간을 합치며 최적을 구한다 | [구간 DP](../lv2-intermediate/04-dynamic-programming/interval-dp/) |
| 두 사람이 번갈아 양 끝에서 하나를 가져가고 각자 최선을 다했을 때의 점수를 묻는다 | [게임 DP](../lv2-intermediate/04-dynamic-programming/game-dp/) |
| 집합의 상태를 외판원처럼 방문 | [비트마스크 DP](../lv2-intermediate/04-dynamic-programming/bitmask-dp/) |
| 모든 마스크에서 각각 그 부분마스크 또는 상위 마스크 전체의 빈도 합이 필요하다 | [부분집합 제타 변환과 SOS DP](../lv4-expert/06-misc/subset-zeta-transform/) |
| 좁고 긴 격자를 차례로 채우며, 이미 채운 쪽에서 경계를 넘어온 타일만 기억하면 된다 | [프로필 DP](../lv3-advanced/07-dp-advanced/profile-dp/) |
| 인접 구간을 합치는 최소 비용 문제에서 최적 분할점이 양옆 구간의 최적점 사이에 놓인다는 근거가 있다 | [크누스 최적화](../lv3-advanced/07-dp-advanced/knuth-optimization/) |
| 문제를 반으로 나눠 같은 문제로 풀 수 있다 | [분할 정복](../lv2-intermediate/05-divide-and-conquer/divide-and-conquer/) |
| 자릿수마다 제약이 있는 수의 개수 | [자릿수 DP](../lv3-advanced/07-dp-advanced/digit-dp/) |
| 기댓값을 구하고 상태 전이가 확률로 주어진다 | [기댓값 DP](../lv3-advanced/07-dp-advanced/expected-value-dp/) |
| 층별 DP에서 이전 층의 분할점을 고른다. 같은 층에서 오른쪽으로 갈수록 최적 분할점이 단조롭게 이동한다 | [분할 정복 최적화](../lv3-advanced/07-dp-advanced/divide-and-conquer-optimization/) |
| `dp[i] = min(dp[j] + b[j]·a[i])` 처럼 직선의 최솟값 | [볼록 껍질 트릭](../lv3-advanced/07-dp-advanced/convex-hull-trick/), [리 차오 트리](../lv4-expert/03-advanced-data-structures/li-chao-tree/) |
| "정확히 `k`개 고르기"의 비용이 볼록이다 | [에일리언 트릭](../lv4-expert/06-misc/aliens-trick/) |
| 수열을 정렬/단조하게 만드는 최소 비용(값 범위가 크다), 이웃 차 제한 | [기울기 트릭](../lv5-master/04-offline-dynamic/slope-trick/) |
| 점화식이 선형이고 `n`이 10^18 | [행렬 거듭제곱](../lv3-advanced/07-dp-advanced/matrix-exponentiation/), [키타마사](../lv4-expert/06-misc/kitamasa/) |
| 수열의 앞부분만 있고 점화식을 모른다 | [벌레캠프–매시](../lv5-master/03-algebra/berlekamp-massey/) |

### 수학

| 문제의 신호 | 후보 |
|---|---|
| 최대공약수, 최소공배수, 서로소 | [유클리드 호제법](../lv1-elementary/06-number-theory/euclidean-algorithm/), [서로소](../lv1-elementary/06-number-theory/relatively-prime/) |
| 소수 판별, 소수 목록, 소인수분해 | [소수 판별](../lv0-basics/02-number-theory/naive-prime-check/), [에라토스테네스의 체](../lv1-elementary/06-number-theory/sieve-of-eratosthenes/), [소인수분해](../lv1-elementary/06-number-theory/prime-factorization/) |
| 약수를 모든 수에 대해 | [약수 체](../lv1-elementary/06-number-theory/divisor-sieve/) |
| 여러 조건 중 하나 이상을 만족하는 수를 센다. 일부 조건을 모두 만족하는 경우의 수는 쉽게 구한다 | [포함배제](../lv2-intermediate/06-number-theory/inclusion-exclusion/) |
| 10^18 이하 수의 소수 판별 / 소인수분해 | [밀러-라빈](../lv4-expert/01-number-theory/miller-rabin/), [폴라드 로](../lv4-expert/01-number-theory/pollard-rho/) |
| 큰 수의 나머지, 모듈러 역원 | [페르마의 소정리](../lv2-intermediate/06-number-theory/fermat-little-theorem/), [모듈러 역원](../lv2-intermediate/06-number-theory/modular-inverse/), [확장 유클리드](../lv3-advanced/02-number-theory/extended-euclidean-algorithm/) |
| 조합의 나머지 (`nCr mod p`) | [조합 mod 소수](../lv2-intermediate/06-number-theory/ncr-mod/), 모듈러가 작으면 [뤼카 정리](../lv4-expert/01-number-theory/lucas-theorem/) |
| 서로 다른 모듈러의 연립 합동식 | [중국인의 나머지 정리](../lv3-advanced/02-number-theory/chinese-remainder-theorem/) |
| 약수/배수에 대한 합을 뒤집기, 서로소인 쌍의 개수 | [뫼비우스 반전](../lv4-expert/01-number-theory/mobius-inversion/) |
| 회전·뒤집기를 같은 것으로 보는 경우의 수 | [번사이드 보조정리](../lv4-expert/01-number-theory/burnside-lemma/) |
| 큰 수의 곱, 다항식의 곱, 합성곱 | [FFT/NTT](../lv4-expert/01-number-theory/fft-ntt/) |
| 생성함수의 역수·로그·지수·거듭제곱, 다점 계산 | [다항식 연산](../lv5-master/03-algebra/polynomial-operations/) |
| `n ≤ 10^10`의 소수 개수, `Σφ`, `Σσ` 같은 곱셈적 함수의 누적합 | [민-25 체](../lv5-master/03-algebra/min-25-sieve/) |
| 돌 게임·승패 판정(합 게임) | [스프라그-그런디](../lv4-expert/06-misc/sprague-grundy/) |
| 정수의 이진 표현, XOR | [비트 연산자](../lv1-elementary/09-bit-manipulation/bitwise-operators/) |
| 주어진 수의 부분집합으로 목표 XOR를 만들 수 있는지, 또는 만들 수 있는 최댓값을 묻는다 | [XOR 선형 기저](../lv4-expert/03-advanced-data-structures/xor-basis/) |

### 문자열

| 문제의 신호 | 후보 |
|---|---|
| 문자열에서 패턴 찾기 | [KMP](../lv2-intermediate/07-strings/kmp/), [라빈-카프](../lv2-intermediate/07-strings/rabin-karp/), [Z 알고리즘](../lv3-advanced/05-strings-advanced/z-algorithm/) |
| 접두사 검색, 사전 | [트라이](../lv2-intermediate/07-strings/trie/) |
| 괄호와 우선순위가 있는 수식을 후위 표기로 바꾸거나 평가한다 | [중위 표기식 파싱](../lv1-elementary/01-data-structures/infix-parsing/) |
| 여러 패턴을 한 번에 찾기 | [아호-코라식](../lv3-advanced/05-strings-advanced/aho-corasick/) |
| 가장 긴 팰린드롬 부분 문자열 | [매내처](../lv3-advanced/05-strings-advanced/manacher/) |
| 서로 다른 회문을 한 번씩 세거나 회문마다 등장 횟수를 집계한다 | [회문 트리](../lv4-expert/05-strings/palindromic-tree/) |
| 부분 문자열의 개수·사전순·가장 긴 공통 부분 | [접미사 배열과 LCP](../lv3-advanced/05-strings-advanced/suffix-array-lcp/), [접미사 자동자](../lv4-expert/05-strings/suffix-automaton/) |

### 기하

| 문제의 신호 | 후보 |
|---|---|
| 세 점의 방향, 선분이 겹치는지 | [CCW](../lv3-advanced/04-geometry/ccw/), [선분 교차](../lv3-advanced/04-geometry/segment-intersection/) |
| 평면에서 가장 가까운 두 입력 점 사이의 거리를 구한다 | [최근접 점 쌍](../lv3-advanced/04-geometry/closest-pair/) |
| 축에 평행한 직사각형이 많이 겹칠 때, 한 번이라도 덮인 부분의 전체 넓이를 구한다 | [직사각형 합집합 스위핑](../lv3-advanced/04-geometry/rectangle-union-sweep/) |
| 점들을 모두 감싸는 가장 작은 볼록 다각형 | [볼록 껍질](../lv3-advanced/04-geometry/convex-hull/) |
| 두 볼록 도형에서 점을 하나씩 골라 더했을 때 만들 수 있는 도형의 경계를 구한다 | [볼록 다각형의 민코프스키 합](../lv4-expert/07-geometry/minkowski-sum/) |
| 반평면들의 공통 영역, 2차원 선형 계획 | [반평면 교집합](../lv4-expert/06-misc/half-plane-intersection/) |

## 풀리지 않을 때

- 제한을 다시 읽습니다. 입력 크기가 풀이를 알려 주는 경우가 많습니다.
- 문제를 **그래프 / DP / 정렬 후 탐색** 중 하나로 바꿔서 볼 수 없는지 생각합니다.
- 작은 입력에서 브루트 포스 결과와 내 풀이를 비교하는 **스트레스 테스트**를 만들어 반례를 찾습니다. 이 저장소의 `test_solution.py`가 같은 방식입니다.

## 추가 선택 기준

| 조건 | 단원 |
|---|---|
| 위치로 직접 읽거나 원소를 끼워 넣는다 | [Lv0 · Array (배열)](../lv0-basics/01-data-structures/array/) |
| 글자별 개수와 대칭을 확인한다 | [Lv0 · String Basics (문자열 기초)](../lv0-basics/01-data-structures/string-basics/) |
| 격자를 90도 돌리거나 행과 열을 교환한다 | [Lv0 · Two-dimensional Array (2차원 배열)](../lv0-basics/01-data-structures/two-dimensional-array/) |
| 진수 표기를 바꾼다 | [Lv0 · Base Conversion (진법 변환)](../lv0-basics/02-number-theory/base-conversion/) |
| 배수나 약수의 목록이 필요하다 | [Lv0 · Divisors and Multiples (약수와 배수)](../lv0-basics/02-number-theory/divisors-and-multiples/) |
| 나머지를 유지하며 덧셈·곱셈한다 | [Lv0 · Modular Arithmetic (나머지 연산)](../lv0-basics/02-number-theory/modular-arithmetic/) |
| 작은 집합에서 순서나 조합을 모두 시도한다 | [Lv0 · Permutations and Combinations (순열과 조합 나열)](../lv0-basics/03-brute-force/permutations-and-combinations/) |
| 여러 줄을 빠르게 읽고 결과를 모아 출력한다 | [Lv0 · Fast I/O (빠른 입출력)](../lv0-basics/04-io-and-complexity/fast-io/) |
| 입력 크기로 반복 횟수의 한계를 추정한다 | [Lv0 · Time Complexity (시간 복잡도와 빅오)](../lv0-basics/04-io-and-complexity/time-complexity/) |
| 규칙에 따라 매 턴의 상태를 그대로 바꾼다 | [Lv0 · Implementation and Simulation (구현·시뮬레이션)](../lv0-basics/05-implementation/simulation/) |
| 문자열을 나누고 다시 결합한다 | [Lv0 · String Processing (문자열 처리)](../lv0-basics/05-implementation/string-processing/) |
| 크기가 작은 같은 형태의 문제로 줄인다 | [Lv0 · Recursion Basics (재귀 함수의 구조)](../lv0-basics/06-recursion/recursion-basics/) |
| 노드 위치를 알고 연결을 바꾼다 | [Lv1 · Linked List (연결 리스트)](../lv1-elementary/01-data-structures/linked-list/) |
| 중복을 없애거나 출현 빈도를 기록한다 | [Lv1 · Set and Dict (집합과 딕셔너리 활용)](../lv1-elementary/01-data-structures/set-and-dict/) |
| 이웃한 두 값의 교환 과정을 추적한다 | [Lv1 · Bubble Sort (버블 정렬)](../lv1-elementary/02-sorting/bubble-sort/) |
| 힙에서 하나씩 꺼내 정렬한다 | [Lv1 · Heap Sort (힙 정렬)](../lv1-elementary/02-sorting/heap-sort/) |
| 거의 정렬된 앞부분에 새 값을 끼운다 | [Lv1 · Insertion Sort (삽입 정렬)](../lv1-elementary/02-sorting/insertion-sort/) |
| 두 정렬 구간을 합치거나 역전 수를 센다 | [Lv1 · Merge Sort (병합 정렬)](../lv1-elementary/02-sorting/merge-sort/) |
| 피벗 양쪽으로 분할한다 | [Lv1 · Quick Sort (퀵 정렬)](../lv1-elementary/02-sorting/quick-sort/) |
| 남은 최솟값을 찾아 앞으로 보낸다 | [Lv1 · Selection Sort (선택 정렬)](../lv1-elementary/02-sorting/selection-sort/) |
| 여러 정렬 기준과 동률 순서가 주어진다 | [Lv1 · Sorting in Practice (정렬 활용)](../lv1-elementary/02-sorting/sort-with-key/) |
| 정점과 간선을 어떤 형식으로 저장할지 정한다 | [Lv1 · Graph (그래프)](../lv1-elementary/05-graph-basics/graph/) |
| 격자에서 이웃 칸의 연결을 찾는다 | [Lv1 · Grid Search (격자 탐색)](../lv1-elementary/05-graph-basics/grid-search/) |
| 이전 선택을 이용해 최적 부분 수열을 만든다 | [Lv1 · DP Practice (1차원·2차원 DP 연습)](../lv1-elementary/07-algorithm-paradigms/dp-practice/) |
| 대기 시간이나 합병 순서를 최적화한다 | [Lv1 · Greedy Patterns (대표 그리디 유형)](../lv1-elementary/07-algorithm-paradigms/greedy-patterns/) |
| 작은 원판 묶음의 이동을 재사용한다 | [Lv1 · Tower of Hanoi (하노이의 탑)](../lv1-elementary/08-recursion/tower-of-hanoi/) |
| 키 순서대로 삽입·삭제하고 이웃 키를 찾는다 | [Lv2 · Binary Search Tree (이진 탐색 트리)](../lv2-intermediate/03-trees/binary-search-tree/) |
| 합의 가능 여부만 필요하고 합 범위가 작다 | [Lv2 · 비트셋 DP와 양팔저울](../lv2-intermediate/04-dynamic-programming/bitset-dp/) |
| 큰 지수의 거듭제곱을 구한다 | [Lv2 · Fast Exponentiation (빠른 거듭제곱)](../lv2-intermediate/05-divide-and-conquer/fast-exponentiation/) |
| N과 서로소인 양의 정수를 N까지 센다 | [Lv2 · Euler's Phi Function (오일러 피 함수, Euler's Totient Function)](../lv2-intermediate/06-number-theory/euler-phi/) |
| 정점 하나를 차단하는 독립 질의를 반복한다 | [Lv3 · 블록-단절점 트리와 정점 삭제 질의](../lv3-advanced/03-graph-advanced/block-cut-tree/) |
| 무방향 그래프에서 정점을 공유하는 블록을 찾는다 | [Lv3 · 정점 이중 연결 요소 (BCC)](../lv3-advanced/03-graph-advanced/vertex-biconnected-components/) |
| 법과 서로소인 밑의 거듭제곱에서 지수를 복원한다 | [Lv4 · 이산 로그 (Baby-step Giant-step)](../lv4-expert/01-number-theory/discrete-logarithm/) |
| 소수 법에서 정해진 위수의 단위근을 구한다 | [Lv4 · 원시근과 단위근](../lv4-expert/01-number-theory/primitive-root/) |
| 점 대입과 직사각형 합이 섞인다 | [Lv4 · 2차원 세그먼트 트리](../lv4-expert/03-advanced-data-structures/segment-tree-2d/) |
| 원형 문자열을 대표하는 최소 회전을 구한다 | [Lv4 · 순환 문자열의 최소 표현](../lv4-expert/05-strings/minimum-rotation/) |
| 고정된 점 집합에 최근접점 질의를 반복한다 | [Lv4 · KD 트리와 최근접점 탐색](../lv4-expert/07-geometry/kd-tree/) |
| 온라인으로 숲의 간선을 바꾸며 성분 합을 묻는다 | [Lv5 · 오일러 투어 트리 (Euler Tour Tree)](../lv5-master/01-dynamic-trees/euler-tour-tree/) |
| 이분 제약이 없는 짝짓기의 가중치 합을 최대화한다 | [Lv5 · 가중 일반 매칭과 원시-쌍대 블로섬](../lv5-master/02-matching-matroid/weighted-blossom/) |
| 외접원 내부가 비어 있는 평면 삼각형을 찾는다 | [Lv5 · 델로네 삼각분할 (Bowyer–Watson)](../lv5-master/05-geometry/delaunay-triangulation/) |
| 수열에 합이 길이의 배수인 구간이 반드시 존재하는지 묻습니다. | [Lv1 · 비둘기집 원리와 배수 구간](../lv1-elementary/06-number-theory/pigeonhole/) |
| 서로 다른 두 스위치를 한 번에 뒤집어 목표 상태를 만들 수 있는지 묻습니다. | [Lv1 · 불변량과 홀짝성](../lv1-elementary/07-algorithm-paradigms/parity-invariant/) |
| 최적값 외에 실제로 거친 위치의 순서가 필요합니다. | [Lv1 · 최단 경로와 선택 복원](../lv1-elementary/05-graph-basics/path-reconstruction/) |
| 같은 물건을 구별되는 여러 상자에 배분합니다. | [Lv2 · 중복순열과 중복조합](../lv2-intermediate/06-number-theory/stars-and-bars/) |
| 복원 없이 여러 번 뽑을 때 성공 확률과 평균 성공 수를 구합니다. | [Lv2 · 조건부 확률과 기댓값](../lv2-intermediate/04-dynamic-programming/basic-probability/) |
| 아무 두 위치를 바꿀 수 있을 때 정렬에 필요한 최소 교환 수를 구합니다. | [Lv2 · 순열의 사이클 분해](../lv2-intermediate/02-graph-algorithms/permutation-cycles/) |
| 겹침 횟수별로 실제 덮인 길이를 나누어 알고 싶습니다. | [Lv2 · 구간 분할과 좌표 이벤트](../lv2-intermediate/08-search-techniques/interval-events/) |
| 같은 상태에서 다음 상태가 항상 같고 반복 횟수가 매우 큽니다. | [Lv2 · 시뮬레이션 주기 건너뛰기](../lv2-intermediate/02-graph-algorithms/cycle-skipping/) |
| 중복 수의 삽입·삭제 사이에 x와의 최대 XOR을 묻습니다. | [Lv3 · 삭제 가능한 이진 트라이](../lv3-advanced/05-strings-advanced/binary-trie/) |
| 볼록 다각형을 포함하는 두 평행선의 최소 간격을 구합니다. | [Lv3 · 회전하는 캘리퍼스와 최소 폭](../lv3-advanced/04-geometry/calipers-width/) |
| 같은 정점과 간선을 다시 지나도 되는 경로를 비용 순으로 셉니다. | [Lv3 · K번째 최단 경로](../lv3-advanced/03-graph-advanced/kth-shortest-walk/) |
| 도로 하나를 막았을 때 최단 거리의 최대 증가량을 구합니다. | [Lv3 · 간선 차단과 대체 경로](../lv3-advanced/03-graph-advanced/replacement-paths/) |
| 직사각형 연립방정식에 해가 없는지, 하나인지, 여러 개인지 판정합니다. | [Lv3 · 가우스 소거와 랭크](../lv3-advanced/02-number-theory/gaussian-elimination/) |
| 두 변수의 차이에 대한 상한과 하한이 동시에 주어집니다. | [Lv3 · 차분 제약 시스템](../lv3-advanced/03-graph-advanced/difference-constraints/) |
| 정적 배열의 구간마다 서로 다른 값의 수를 구합니다. | [Lv3 · 마지막 등장 위치 쿼리](../lv3-advanced/06-query-techniques/last-occurrence-queries/) |
| 좌표 범위가 크고 미리 압축할 수 없는 점 갱신이 들어옵니다. | [Lv3 · 희소 세그먼트 트리](../lv3-advanced/01-range-query-structures/sparse-segment-tree/) |
| 한 팀의 비용을 알 때 전체 인원을 겹치지 않는 팀으로 분할합니다. | [Lv3 · 부분집합 분할 DP와 3ⁿ 전이](../lv3-advanced/07-dp-advanced/submask-partition/) |
| 시작점에서 각 정점까지 최소 비용과 그 비용을 이루는 경로 수가 필요합니다. | [Lv3 · 최단 경로 개수와 DAG 전파](../lv3-advanced/03-graph-advanced/shortest-path-count/) |
| 구간의 모든 값을 상한으로 자르고 구간 합·최댓값을 묻습니다. | [Lv4 · 세그먼트 트리 비츠](../lv4-expert/03-advanced-data-structures/segment-tree-beats/) |
| 서브트리의 가장 흔한 색과 빈도를 모두 구합니다. | [Lv4 · 동적 세그먼트 트리 병합](../lv4-expert/03-advanced-data-structures/segment-tree-merge/) |
| 모든 서브트리의 색 종류 수를 하나의 전역 빈도표로 구합니다. | [Lv4 · DSU on Tree와 빈도 바구니](../lv4-expert/02-tree-decomposition/dsu-on-tree/) |
| 큰 트리에서 선택한 k개 정점 쌍의 거리 합을 반복 질의합니다. | [Lv4 · 가상 트리와 거리 합](../lv4-expert/02-tree-decomposition/virtual-tree/) |
| 음수 간선이 있는 희소 방향 그래프에서 모든 쌍의 거리를 구합니다. | [Lv4 · 존슨 알고리즘](../lv4-expert/04-flow-matching/johnson/) |
| 간선 하한과 정점 순공급을 만족하며 총수송 비용을 최소화합니다. | [Lv4 · 최소 비용 순환 유량](../lv4-expert/04-flow-matching/min-cost-circulation/) |
| 1부터 N까지의 약수 개수와 약수 합을 모두 더하되 체를 만들기 어렵습니다. | [Lv4 · 디리클레 쌍곡선 방법](../lv4-expert/01-number-theory/dirichlet-hyperbola/) |
| 소수 p에서 x²≡a의 해가 존재하는지와 실제 해를 구합니다. | [Lv4 · 톤넬리–섕크스](../lv4-expert/01-number-theory/tonelli-shanks/) |
| 소수 p에서 원시근 g의 지수를 구할 때 p−1의 소인수가 작습니다. | [Lv4 · 폴리그–헬먼 이산 로그](../lv4-expert/01-number-theory/pohlig-hellman/) |
| 두 마스크를 XOR한 값마다 가중치 곱의 합을 구합니다. | [Lv4 · 월시–하다마르 변환과 XOR 합성곱](../lv4-expert/01-number-theory/walsh-hadamard/) |
| 연립합동식에서 해의 개수와 대표 해가 필요합니다. | [Lv4 · 소수 법 가우스 소거](../lv4-expert/01-number-theory/modular-elimination/) |
| 빠른 문자열 해시 후보를 얻은 뒤 충돌에도 정확한 위치를 보장합니다. | [Lv4 · 해시 충돌과 결정적 문자열 검증](../lv4-expert/05-strings/exact-hash-matching/) |
| 문자열의 부분 문자열을 탐색하고 압축된 간선 길이로 종류 수를 구합니다. | [Lv5 · 접미사 트리의 간선 압축](../lv5-master/06-strings/suffix-tree/) |
| 행렬 항을 상수 시간에 평가할 수 있고 모든 부분행렬의 행 최솟값 위치가 단조입니다. | [Lv5 · SMAWK와 완전 단조 행렬](../lv5-master/04-offline-dynamic/smawk/) |
| 곱셈적 함수의 합을 제곱 인수가 많은 작은 후보들로 줄입니다. | [Lv5 · 파워풀 수 체](../lv5-master/03-algebra/powerful-sieve/) |
| 두 다항식을 합성한 F(G(x))의 처음 n개 계수를 구합니다. | [Lv5 · 다항식 합성과 블록 분할](../lv5-master/03-algebra/polynomial-composition/) |
| Y=xΦ(Y)를 만족하는 급수에서 n차 계수 하나를 구합니다. | [Lv5 · 라그랑주 역전과 합성 역함수](../lv5-master/03-algebra/lagrange-inversion/) |
| 직사각형 안에서 각 시설이 가장 가까운 영역의 넓이를 구합니다. | [Lv5 · 보로노이 다이어그램과 영역 절단](../lv5-master/05-geometry/voronoi/) |
| 점들이 들어오고 나갈 때 방향마다 내적의 최댓값을 구합니다. | [Lv5 · 삽입·삭제가 있는 동적 볼록 껍질](../lv5-master/05-geometry/dynamic-convex-hull/) |
| 두 벡터씩 묶인 항목 중 합쳐서 독립을 유지하는 최대 쌍 수를 구합니다. | [Lv5 · 선형 매트로이드 패리티](../lv5-master/02-matching-matroid/matroid-parity/) |
| 간선을 붙이고 자르면서 연결 성분의 지름을 구합니다. | [Lv5 · 동적 탑 트리와 연결 성분의 지름](../lv5-master/01-dynamic-trees/dynamic-top-tree/) |
| 홀수 사이클이 있는 그래프에서 같은 길이의 최단 증가 경로들을 한꺼번에 뒤집습니다. | [Lv5 · Micali–Vazirani의 최단 증가 경로 단계](../lv5-master/02-matching-matroid/micali-vazirani/) |
