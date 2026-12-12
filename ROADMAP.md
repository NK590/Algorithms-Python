# 로드맵

기본 과정(Lv0~3)과 분야별 심화 과정(Lv4~5)의 학습 목표, 선수 관계, 연습문제를 정리했습니다.

- `[x]` 저장소에 문서와 코드가 있습니다. (품질 상태는 [레벨별 README](README.md#레벨)의 `상태`로 확인하세요)
- `[ ]` 아직 없는 주제입니다. (예정)

레벨은 선수 지식과 구현 복잡도를 기준으로 나눕니다. 단계 이름은 Lv0 Bronze · Lv1 Silver · Lv2 Gold · Lv3 Platinum · Lv4 Diamond · Lv5 Ruby이며, 외부 채점 사이트의 문제 등급과 일대일로 대응하지 않습니다.

## 1판 학습 목표

각 칸은 독자가 직접 해볼 과제 하나입니다. 단원 링크에는 설명·참고 구현·테스트가 있고, 번호 링크는 배운 내용을 적용할 백준 문제입니다. 앞의 두 칸을 먼저 익히고 오른쪽 칸에서 제약이나 출력이 어떻게 달라지는지 확인하세요.

| 분야 | 기본 동작을 설명하기 | 풀이를 선택하고 구현하기 | 조건이 바뀐 문제에 적용하기 |
|---|---|---|---|
| 구현 | 종료 표식 없이 입력을 끝까지 읽기. [입출력](lv0-basics/04-io-and-complexity/fast-io/) · [10951](https://acmicpc.net/problem/10951) | 경계에서 시각을 전날로 되돌리기. [시뮬레이션](lv0-basics/05-implementation/simulation/) · [2884](https://acmicpc.net/problem/2884) | 방향과 방문 상태로 격자 이동을 재현하기. [2차원 시뮬레이션](lv0-basics/05-implementation/simulation/) · [10157](https://acmicpc.net/problem/10157) |
| 탐색·정렬 | 빠짐없이 후보를 나열하고 정답 판정하기. [완전 탐색](lv0-basics/03-brute-force/brute-force/) · [2798](https://acmicpc.net/problem/2798) | 두 조건의 우선순위를 정렬 키로 표현하기. [정렬 활용](lv1-elementary/02-sorting/sort-with-key/) · [1181](https://acmicpc.net/problem/1181) | 답을 판정 문제로 바꿔 가능한 최댓값 찾기. [매개변수 탐색](lv2-intermediate/08-search-techniques/parametric-search/) · [1654](https://acmicpc.net/problem/1654) |
| 자료구조 | 중첩된 괄호를 닫히는 순서로 대조하기. [스택](lv1-elementary/01-data-structures/stack/) · [4949](https://acmicpc.net/problem/4949) | 값이 수시로 추가될 때 최솟값 꺼내기. [힙](lv1-elementary/01-data-structures/priority-queue/) · [1927](https://acmicpc.net/problem/1927) | 값 갱신과 구간 최솟값 질의를 함께 처리하기. [세그먼트 트리](lv3-advanced/01-range-query-structures/segment-tree/) · [14438](https://acmicpc.net/problem/14438) |
| 그래프·트리 | 간선 수가 가장 적은 경로의 길이 구하기. [BFS](lv1-elementary/05-graph-basics/bfs/) · [2644](https://acmicpc.net/problem/2644) | 비음수 가중치에서 최단 경로까지 복원하기. [다익스트라](lv2-intermediate/01-shortest-path/dijkstra/) · [11779](https://acmicpc.net/problem/11779) | 트리에서 루트를 옮길 때 달라지는 기여분만 갱신하기. [리루팅](lv2-intermediate/03-trees/rerooting/) · [24232](https://acmicpc.net/problem/24232) |
| 동적 계획법 | 한 물건을 두 번 고르지 않도록 표 채우기. [배낭](lv2-intermediate/04-dynamic-programming/knapsack/) · [12865](https://acmicpc.net/problem/12865) | 마지막 분할을 정해 구간의 최소 비용 구하기. [구간 DP](lv2-intermediate/04-dynamic-programming/interval-dp/) · [11049](https://acmicpc.net/problem/11049) | 격자 경계의 점유 상태만 남겨 타일 배치 수 세기. [프로필 DP](lv3-advanced/07-dp-advanced/profile-dp/) · [1648](https://acmicpc.net/problem/1648) |
| 수학 | 나머지 연산을 반복해 최대공약수 구하기. [유클리드 알고리즘](lv1-elementary/06-number-theory/euclidean-algorithm/) · [2609](https://acmicpc.net/problem/2609) | 소수로 나눈 이항 계수 계산하기. [조합](lv2-intermediate/06-number-theory/ncr-mod/) · [11401](https://acmicpc.net/problem/11401) | 여러 조건에 동시에 걸리는 수의 중복 제거하기. [포함배제](lv2-intermediate/06-number-theory/inclusion-exclusion/) · [17436](https://acmicpc.net/problem/17436) |
| 문자열 | 질의 문자열이 사전 단어 하나 이상의 접두사인지 판정하기. [트라이](lv2-intermediate/07-strings/trie/) · [14426](https://acmicpc.net/problem/14426) | 겹쳐 나타나는 패턴의 시작 위치 모두 찾기. [KMP](lv2-intermediate/07-strings/kmp/) · [1786](https://acmicpc.net/problem/1786) | 접미사 순서와 공통 접두사로 반복 부분 문자열 찾기. [접미사 배열](lv3-advanced/05-strings-advanced/suffix-array-lcp/) · [1605](https://acmicpc.net/problem/1605) |
| 기하 | 세 정수 좌표의 회전 방향 구하기. [외적](lv3-advanced/04-geometry/ccw/) · [11758](https://acmicpc.net/problem/11758) | 일직선 위에서 겹치는 선분까지 교차 판정하기. [선분 교차](lv3-advanced/04-geometry/segment-intersection/) · [17387](https://acmicpc.net/problem/17387) | 큰 점 집합에서 비교할 후보를 줄여 최소 거리 제곱 구하기. [최근접 점 쌍](lv3-advanced/04-geometry/closest-pair/) · [2261](https://acmicpc.net/problem/2261) |

이 표에서 정한 핵심 목표는 분야별 3개씩 총 24개이며, 24개 모두 설명·구현·백준 연습으로 연결됩니다. 레벨을 마친 뒤에는 [종합 복습](docs/reference-guide.md#단원-이름을-가리고-푸는-종합-복습)을 이용하세요. 풀이에 필요한 개념이 실제 기출에서 어떻게 결합되는지는 [기출 종합 평가](docs/contest-review.md)에서 문제를 먼저 푼 뒤 확인할 수 있습니다.

## 개념 선행 관계

현재 저장소에 있는 개념들의 선행 관계입니다. 각 개념 문서의 `prerequisites`에서 자동으로 만들어집니다. (`python tools/gen_index.py`)

<!-- GRAPH:START -->
```mermaid
flowchart LR
  n_array["array"]
  n_two_dimensional_array["two-dimensional-array"]
  n_string_basics["string-basics"]
  n_naive_prime_check["naive-prime-check"]
  n_divisors_and_multiples["divisors-and-multiples"]
  n_base_conversion["base-conversion"]
  n_modular_arithmetic["modular-arithmetic"]
  n_brute_force["brute-force"]
  n_permutations_and_combinations["permutations-and-combinations"]
  n_fast_io["fast-io"]
  n_time_complexity["time-complexity"]
  n_simulation["simulation"]
  n_string_processing["string-processing"]
  n_recursion_basics["recursion-basics"]
  n_stack["stack"]
  n_infix_parsing["infix-parsing"]
  n_queue["queue"]
  n_deque["deque"]
  n_linked_list["linked-list"]
  n_hash_table["hash-table"]
  n_priority_queue["priority-queue"]
  n_set_and_dict["set-and-dict"]
  n_bubble_sort["bubble-sort"]
  n_selection_sort["selection-sort"]
  n_insertion_sort["insertion-sort"]
  n_merge_sort["merge-sort"]
  n_quick_sort["quick-sort"]
  n_heap_sort["heap-sort"]
  n_sort_with_key["sort-with-key"]
  n_binary_search["binary-search"]
  n_lower_upper_bound["lower-upper-bound"]
  n_prefix_sum["prefix-sum"]
  n_two_dimensional_prefix_sum["two-dimensional-prefix-sum"]
  n_two_pointers["two-pointers"]
  n_two_dimensional_difference_array["two-dimensional-difference-array"]
  n_graph["graph"]
  n_tree["tree"]
  n_dfs["dfs"]
  n_bfs["bfs"]
  n_tree_traversal["tree-traversal"]
  n_grid_search["grid-search"]
  n_connected_components["connected-components"]
  n_synchronous_grid["synchronous-grid"]
  n_multi_source_bfs["multi-source-bfs"]
  n_path_reconstruction["path-reconstruction"]
  n_euclidean_algorithm["euclidean-algorithm"]
  n_relatively_prime["relatively-prime"]
  n_sieve_of_eratosthenes["sieve-of-eratosthenes"]
  n_prime_factorization["prime-factorization"]
  n_divisor_sieve["divisor-sieve"]
  n_pigeonhole["pigeonhole"]
  n_greedy["greedy"]
  n_backtracking["backtracking"]
  n_dynamic_programming["dynamic-programming"]
  n_greedy_patterns["greedy-patterns"]
  n_dp_practice["dp-practice"]
  n_parity_invariant["parity-invariant"]
  n_tower_of_hanoi["tower-of-hanoi"]
  n_bitwise_operators["bitwise-operators"]
  n_bitmask["bitmask"]
  n_dijkstra["dijkstra"]
  n_bellman_ford["bellman-ford"]
  n_floyd_warshall["floyd-warshall"]
  n_zero_one_bfs["zero-one-bfs"]
  n_state_space_bfs["state-space-bfs"]
  n_union_find["union-find"]
  n_topological_sort["topological-sort"]
  n_kruskal["kruskal"]
  n_prim["prim"]
  n_bipartite_graph["bipartite-graph"]
  n_functional_graph["functional-graph"]
  n_eulerian_trail["eulerian-trail"]
  n_permutation_cycles["permutation-cycles"]
  n_cycle_skipping["cycle-skipping"]
  n_binary_search_tree["binary-search-tree"]
  n_tree_dp["tree-dp"]
  n_tree_diameter["tree-diameter"]
  n_rerooting["rerooting"]
  n_knapsack["knapsack"]
  n_lis["lis"]
  n_lcs["lcs"]
  n_interval_dp["interval-dp"]
  n_bitmask_dp["bitmask-dp"]
  n_lexicographic_unranking["lexicographic-unranking"]
  n_game_dp["game-dp"]
  n_bitset_dp["bitset-dp"]
  n_basic_probability["basic-probability"]
  n_divide_and_conquer["divide-and-conquer"]
  n_fast_exponentiation["fast-exponentiation"]
  n_euler_phi["euler-phi"]
  n_fermat_little_theorem["fermat-little-theorem"]
  n_modular_inverse["modular-inverse"]
  n_ncr_mod["ncr-mod"]
  n_inclusion_exclusion["inclusion-exclusion"]
  n_stars_and_bars["stars-and-bars"]
  n_kmp["kmp"]
  n_rabin_karp["rabin-karp"]
  n_trie["trie"]
  n_parametric_search["parametric-search"]
  n_monotonic_stack["monotonic-stack"]
  n_sliding_window["sliding-window"]
  n_coordinate_compression["coordinate-compression"]
  n_sweeping["sweeping"]
  n_numerical_search["numerical-search"]
  n_interval_events["interval-events"]
  n_constructive_algorithms["constructive-algorithms"]
  n_deadline_scheduling["deadline-scheduling"]
  n_weighted_interval_scheduling["weighted-interval-scheduling"]
  n_fenwick_tree["fenwick-tree"]
  n_segment_tree["segment-tree"]
  n_lazy_propagation["lazy-propagation"]
  n_sparse_table["sparse-table"]
  n_sparse_segment_tree["sparse-segment-tree"]
  n_extended_euclidean_algorithm["extended-euclidean-algorithm"]
  n_chinese_remainder_theorem["chinese-remainder-theorem"]
  n_gaussian_elimination["gaussian-elimination"]
  n_lca["lca"]
  n_scc["scc"]
  n_two_sat["two-sat"]
  n_articulation_and_bridges["articulation-and-bridges"]
  n_dinic["dinic"]
  n_bipartite_matching["bipartite-matching"]
  n_subtree_flattening["subtree-flattening"]
  n_weighted_union_find["weighted-union-find"]
  n_state_space_dijkstra["state-space-dijkstra"]
  n_small_to_large["small-to-large"]
  n_vertex_biconnected_components["vertex-biconnected-components"]
  n_block_cut_tree["block-cut-tree"]
  n_kth_shortest_walk["kth-shortest-walk"]
  n_replacement_paths["replacement-paths"]
  n_difference_constraints["difference-constraints"]
  n_shortest_path_count["shortest-path-count"]
  n_ccw["ccw"]
  n_segment_intersection["segment-intersection"]
  n_convex_hull["convex-hull"]
  n_closest_pair["closest-pair"]
  n_rectangle_union_sweep["rectangle-union-sweep"]
  n_calipers_width["calipers-width"]
  n_z_algorithm["z-algorithm"]
  n_manacher["manacher"]
  n_aho_corasick["aho-corasick"]
  n_suffix_array_lcp["suffix-array-lcp"]
  n_binary_trie["binary-trie"]
  n_mos_algorithm["mos-algorithm"]
  n_sqrt_decomposition["sqrt-decomposition"]
  n_meet_in_the_middle["meet-in-the-middle"]
  n_offline_sorting_queries["offline-sorting-queries"]
  n_last_occurrence_queries["last-occurrence-queries"]
  n_digit_dp["digit-dp"]
  n_expected_value_dp["expected-value-dp"]
  n_divide_and_conquer_optimization["divide-and-conquer-optimization"]
  n_convex_hull_trick["convex-hull-trick"]
  n_matrix_exponentiation["matrix-exponentiation"]
  n_profile_dp["profile-dp"]
  n_knuth_optimization["knuth-optimization"]
  n_monotone_deque_dp["monotone-deque-dp"]
  n_submask_partition["submask-partition"]
  n_miller_rabin["miller-rabin"]
  n_pollard_rho["pollard-rho"]
  n_fft_ntt["fft-ntt"]
  n_mobius_inversion["mobius-inversion"]
  n_lucas_theorem["lucas-theorem"]
  n_burnside_lemma["burnside-lemma"]
  n_discrete_logarithm["discrete-logarithm"]
  n_primitive_root["primitive-root"]
  n_dirichlet_hyperbola["dirichlet-hyperbola"]
  n_tonelli_shanks["tonelli-shanks"]
  n_pohlig_hellman["pohlig-hellman"]
  n_walsh_hadamard["walsh-hadamard"]
  n_modular_elimination["modular-elimination"]
  n_heavy_light_decomposition["heavy-light-decomposition"]
  n_centroid_decomposition["centroid-decomposition"]
  n_dsu_on_tree["dsu-on-tree"]
  n_virtual_tree["virtual-tree"]
  n_persistent_segment_tree["persistent-segment-tree"]
  n_merge_sort_tree["merge-sort-tree"]
  n_wavelet_tree["wavelet-tree"]
  n_li_chao_tree["li-chao-tree"]
  n_treap["treap"]
  n_splay_tree["splay-tree"]
  n_parallel_binary_search["parallel-binary-search"]
  n_xor_basis["xor-basis"]
  n_segment_tree_2d["segment-tree-2d"]
  n_segment_tree_beats["segment-tree-beats"]
  n_segment_tree_merge["segment-tree-merge"]
  n_bounded_circulation["bounded-circulation"]
  n_min_cost_max_flow["min-cost-max-flow"]
  n_hungarian_algorithm["hungarian-algorithm"]
  n_johnson["johnson"]
  n_min_cost_circulation["min-cost-circulation"]
  n_suffix_automaton["suffix-automaton"]
  n_palindromic_tree["palindromic-tree"]
  n_minimum_rotation["minimum-rotation"]
  n_exact_hash_matching["exact-hash-matching"]
  n_kitamasa["kitamasa"]
  n_sprague_grundy["sprague-grundy"]
  n_aliens_trick["aliens-trick"]
  n_half_plane_intersection["half-plane-intersection"]
  n_subset_zeta_transform["subset-zeta-transform"]
  n_minkowski_sum["minkowski-sum"]
  n_kd_tree["kd-tree"]
  n_link_cut_tree["link-cut-tree"]
  n_top_tree["top-tree"]
  n_euler_tour_tree["euler-tour-tree"]
  n_dynamic_top_tree["dynamic-top-tree"]
  n_blossom["blossom"]
  n_matroid_intersection["matroid-intersection"]
  n_weighted_blossom["weighted-blossom"]
  n_matroid_parity["matroid-parity"]
  n_micali_vazirani["micali-vazirani"]
  n_berlekamp_massey["berlekamp-massey"]
  n_polynomial_operations["polynomial-operations"]
  n_min_25_sieve["min-25-sieve"]
  n_powerful_sieve["powerful-sieve"]
  n_polynomial_composition["polynomial-composition"]
  n_lagrange_inversion["lagrange-inversion"]
  n_offline_dynamic_connectivity["offline-dynamic-connectivity"]
  n_slope_trick["slope-trick"]
  n_smawk["smawk"]
  n_delaunay_triangulation["delaunay-triangulation"]
  n_voronoi["voronoi"]
  n_dynamic_convex_hull["dynamic-convex-hull"]
  n_suffix_tree["suffix-tree"]
  n_array --> n_two_dimensional_array
  n_array --> n_string_basics
  n_naive_prime_check --> n_divisors_and_multiples
  n_brute_force --> n_permutations_and_combinations
  n_recursion_basics --> n_permutations_and_combinations
  n_two_dimensional_array --> n_simulation
  n_string_basics --> n_string_processing
  n_array --> n_stack
  n_stack --> n_infix_parsing
  n_string_basics --> n_infix_parsing
  n_array --> n_queue
  n_queue --> n_deque
  n_stack --> n_deque
  n_array --> n_linked_list
  n_array --> n_hash_table
  n_queue --> n_priority_queue
  n_hash_table --> n_set_and_dict
  n_array --> n_bubble_sort
  n_array --> n_selection_sort
  n_array --> n_insertion_sort
  n_array --> n_merge_sort
  n_array --> n_quick_sort
  n_priority_queue --> n_heap_sort
  n_merge_sort --> n_sort_with_key
  n_set_and_dict --> n_sort_with_key
  n_array --> n_binary_search
  n_binary_search --> n_lower_upper_bound
  n_array --> n_prefix_sum
  n_prefix_sum --> n_two_dimensional_prefix_sum
  n_two_dimensional_array --> n_two_dimensional_prefix_sum
  n_array --> n_two_pointers
  n_prefix_sum --> n_two_dimensional_difference_array
  n_two_dimensional_prefix_sum --> n_two_dimensional_difference_array
  n_array --> n_graph
  n_graph --> n_tree
  n_graph --> n_dfs
  n_stack --> n_dfs
  n_graph --> n_bfs
  n_queue --> n_bfs
  n_tree --> n_tree_traversal
  n_dfs --> n_tree_traversal
  n_two_dimensional_array --> n_grid_search
  n_dfs --> n_grid_search
  n_bfs --> n_grid_search
  n_dfs --> n_connected_components
  n_bfs --> n_connected_components
  n_two_dimensional_array --> n_synchronous_grid
  n_simulation --> n_synchronous_grid
  n_bfs --> n_multi_source_bfs
  n_grid_search --> n_multi_source_bfs
  n_bfs --> n_path_reconstruction
  n_divisors_and_multiples --> n_euclidean_algorithm
  n_modular_arithmetic --> n_euclidean_algorithm
  n_euclidean_algorithm --> n_relatively_prime
  n_naive_prime_check --> n_sieve_of_eratosthenes
  n_naive_prime_check --> n_prime_factorization
  n_sieve_of_eratosthenes --> n_prime_factorization
  n_divisors_and_multiples --> n_divisor_sieve
  n_sieve_of_eratosthenes --> n_divisor_sieve
  n_modular_arithmetic --> n_pigeonhole
  n_prefix_sum --> n_pigeonhole
  n_sort_with_key --> n_greedy
  n_brute_force --> n_backtracking
  n_dfs --> n_backtracking
  n_recursion_basics --> n_backtracking
  n_array --> n_dynamic_programming
  n_recursion_basics --> n_dynamic_programming
  n_brute_force --> n_dynamic_programming
  n_greedy --> n_greedy_patterns
  n_priority_queue --> n_greedy_patterns
  n_stack --> n_greedy_patterns
  n_dynamic_programming --> n_dp_practice
  n_bitwise_operators --> n_parity_invariant
  n_recursion_basics --> n_tower_of_hanoi
  n_base_conversion --> n_bitwise_operators
  n_bitwise_operators --> n_bitmask
  n_brute_force --> n_bitmask
  n_bfs --> n_dijkstra
  n_priority_queue --> n_dijkstra
  n_graph --> n_bellman_ford
  n_graph --> n_floyd_warshall
  n_dynamic_programming --> n_floyd_warshall
  n_bfs --> n_zero_one_bfs
  n_deque --> n_zero_one_bfs
  n_bfs --> n_state_space_bfs
  n_grid_search --> n_state_space_bfs
  n_bitmask --> n_state_space_bfs
  n_tree --> n_union_find
  n_array --> n_union_find
  n_graph --> n_topological_sort
  n_bfs --> n_topological_sort
  n_union_find --> n_kruskal
  n_sort_with_key --> n_kruskal
  n_greedy --> n_kruskal
  n_priority_queue --> n_prim
  n_graph --> n_prim
  n_bfs --> n_bipartite_graph
  n_connected_components --> n_bipartite_graph
  n_topological_sort --> n_functional_graph
  n_bitwise_operators --> n_functional_graph
  n_graph --> n_eulerian_trail
  n_connected_components --> n_eulerian_trail
  n_stack --> n_eulerian_trail
  n_functional_graph --> n_permutation_cycles
  n_functional_graph --> n_cycle_skipping
  n_simulation --> n_cycle_skipping
  n_tree --> n_binary_search_tree
  n_binary_search --> n_binary_search_tree
  n_tree_traversal --> n_binary_search_tree
  n_tree --> n_tree_dp
  n_dynamic_programming --> n_tree_dp
  n_dp_practice --> n_tree_dp
  n_tree --> n_tree_diameter
  n_bfs --> n_tree_diameter
  n_tree_dp --> n_rerooting
  n_tree_traversal --> n_rerooting
  n_dynamic_programming --> n_knapsack
  n_dp_practice --> n_knapsack
  n_greedy --> n_knapsack
  n_dp_practice --> n_lis
  n_binary_search --> n_lis
  n_lower_upper_bound --> n_lis
  n_dp_practice --> n_lcs
  n_string_basics --> n_lcs
  n_dp_practice --> n_interval_dp
  n_prefix_sum --> n_interval_dp
  n_bitmask --> n_bitmask_dp
  n_dp_practice --> n_bitmask_dp
  n_permutations_and_combinations --> n_lexicographic_unranking
  n_dynamic_programming --> n_lexicographic_unranking
  n_dynamic_programming --> n_game_dp
  n_interval_dp --> n_game_dp
  n_knapsack --> n_bitset_dp
  n_bitmask --> n_bitset_dp
  n_stars_and_bars --> n_basic_probability
  n_tower_of_hanoi --> n_divide_and_conquer
  n_merge_sort --> n_divide_and_conquer
  n_recursion_basics --> n_divide_and_conquer
  n_divide_and_conquer --> n_fast_exponentiation
  n_modular_arithmetic --> n_fast_exponentiation
  n_bitwise_operators --> n_fast_exponentiation
  n_prime_factorization --> n_euler_phi
  n_relatively_prime --> n_euler_phi
  n_sieve_of_eratosthenes --> n_euler_phi
  n_fast_exponentiation --> n_fermat_little_theorem
  n_modular_arithmetic --> n_fermat_little_theorem
  n_relatively_prime --> n_fermat_little_theorem
  n_fermat_little_theorem --> n_modular_inverse
  n_euler_phi --> n_modular_inverse
  n_euclidean_algorithm --> n_modular_inverse
  n_modular_arithmetic --> n_modular_inverse
  n_modular_inverse --> n_ncr_mod
  n_fermat_little_theorem --> n_ncr_mod
  n_fast_exponentiation --> n_ncr_mod
  n_permutations_and_combinations --> n_ncr_mod
  n_two_dimensional_prefix_sum --> n_inclusion_exclusion
  n_permutations_and_combinations --> n_inclusion_exclusion
  n_euclidean_algorithm --> n_inclusion_exclusion
  n_permutations_and_combinations --> n_stars_and_bars
  n_string_basics --> n_kmp
  n_time_complexity --> n_kmp
  n_hash_table --> n_rabin_karp
  n_modular_arithmetic --> n_rabin_karp
  n_binary_search --> n_rabin_karp
  n_tree --> n_trie
  n_hash_table --> n_trie
  n_set_and_dict --> n_trie
  n_binary_search --> n_parametric_search
  n_lower_upper_bound --> n_parametric_search
  n_greedy --> n_parametric_search
  n_stack --> n_monotonic_stack
  n_time_complexity --> n_monotonic_stack
  n_two_pointers --> n_sliding_window
  n_deque --> n_sliding_window
  n_monotonic_stack --> n_sliding_window
  n_sort_with_key --> n_coordinate_compression
  n_lower_upper_bound --> n_coordinate_compression
  n_set_and_dict --> n_coordinate_compression
  n_sort_with_key --> n_sweeping
  n_priority_queue --> n_sweeping
  n_coordinate_compression --> n_sweeping
  n_binary_search --> n_numerical_search
  n_parametric_search --> n_numerical_search
  n_sweeping --> n_interval_events
  n_brute_force --> n_constructive_algorithms
  n_string_basics --> n_constructive_algorithms
  n_greedy_patterns --> n_deadline_scheduling
  n_priority_queue --> n_deadline_scheduling
  n_dynamic_programming --> n_weighted_interval_scheduling
  n_lower_upper_bound --> n_weighted_interval_scheduling
  n_greedy --> n_weighted_interval_scheduling
  n_prefix_sum --> n_fenwick_tree
  n_bitwise_operators --> n_fenwick_tree
  n_coordinate_compression --> n_fenwick_tree
  n_tree --> n_segment_tree
  n_divide_and_conquer --> n_segment_tree
  n_prefix_sum --> n_segment_tree
  n_segment_tree --> n_lazy_propagation
  n_recursion_basics --> n_lazy_propagation
  n_segment_tree --> n_sparse_table
  n_bitwise_operators --> n_sparse_table
  n_dynamic_programming --> n_sparse_table
  n_segment_tree --> n_sparse_segment_tree
  n_euclidean_algorithm --> n_extended_euclidean_algorithm
  n_modular_inverse --> n_extended_euclidean_algorithm
  n_extended_euclidean_algorithm --> n_chinese_remainder_theorem
  n_modular_inverse --> n_chinese_remainder_theorem
  n_modular_arithmetic --> n_gaussian_elimination
  n_tree --> n_lca
  n_bfs --> n_lca
  n_sparse_table --> n_lca
  n_functional_graph --> n_lca
  n_dfs --> n_scc
  n_topological_sort --> n_scc
  n_scc --> n_two_sat
  n_graph --> n_two_sat
  n_dfs --> n_articulation_and_bridges
  n_scc --> n_articulation_and_bridges
  n_bfs --> n_dinic
  n_dfs --> n_dinic
  n_graph --> n_dinic
  n_dfs --> n_bipartite_matching
  n_bfs --> n_bipartite_matching
  n_bipartite_graph --> n_bipartite_matching
  n_tree_traversal --> n_subtree_flattening
  n_fenwick_tree --> n_subtree_flattening
  n_union_find --> n_weighted_union_find
  n_dijkstra --> n_state_space_dijkstra
  n_state_space_bfs --> n_state_space_dijkstra
  n_set_and_dict --> n_small_to_large
  n_union_find --> n_small_to_large
  n_articulation_and_bridges --> n_vertex_biconnected_components
  n_vertex_biconnected_components --> n_block_cut_tree
  n_lca --> n_block_cut_tree
  n_dijkstra --> n_kth_shortest_walk
  n_dijkstra --> n_replacement_paths
  n_path_reconstruction --> n_replacement_paths
  n_bellman_ford --> n_difference_constraints
  n_topological_sort --> n_shortest_path_count
  n_dijkstra --> n_shortest_path_count
  n_time_complexity --> n_ccw
  n_sort_with_key --> n_ccw
  n_ccw --> n_segment_intersection
  n_union_find --> n_segment_intersection
  n_ccw --> n_convex_hull
  n_sort_with_key --> n_convex_hull
  n_divide_and_conquer --> n_closest_pair
  n_merge_sort --> n_closest_pair
  n_sweeping --> n_rectangle_union_sweep
  n_segment_tree --> n_rectangle_union_sweep
  n_coordinate_compression --> n_rectangle_union_sweep
  n_convex_hull --> n_calipers_width
  n_kmp --> n_z_algorithm
  n_time_complexity --> n_z_algorithm
  n_z_algorithm --> n_manacher
  n_two_pointers --> n_manacher
  n_time_complexity --> n_manacher
  n_trie --> n_aho_corasick
  n_kmp --> n_aho_corasick
  n_z_algorithm --> n_suffix_array_lcp
  n_sort_with_key --> n_suffix_array_lcp
  n_sparse_table --> n_suffix_array_lcp
  n_trie --> n_binary_trie
  n_bitmask --> n_binary_trie
  n_two_pointers --> n_mos_algorithm
  n_sort_with_key --> n_mos_algorithm
  n_coordinate_compression --> n_mos_algorithm
  n_prefix_sum --> n_sqrt_decomposition
  n_lower_upper_bound --> n_sqrt_decomposition
  n_time_complexity --> n_sqrt_decomposition
  n_bitmask --> n_meet_in_the_middle
  n_binary_search --> n_meet_in_the_middle
  n_lower_upper_bound --> n_meet_in_the_middle
  n_fenwick_tree --> n_offline_sorting_queries
  n_sweeping --> n_offline_sorting_queries
  n_offline_sorting_queries --> n_last_occurrence_queries
  n_dynamic_programming --> n_digit_dp
  n_prefix_sum --> n_digit_dp
  n_dynamic_programming --> n_expected_value_dp
  n_modular_inverse --> n_expected_value_dp
  n_dynamic_programming --> n_divide_and_conquer_optimization
  n_divide_and_conquer --> n_divide_and_conquer_optimization
  n_prefix_sum --> n_divide_and_conquer_optimization
  n_dynamic_programming --> n_convex_hull_trick
  n_ccw --> n_convex_hull_trick
  n_binary_search --> n_convex_hull_trick
  n_fast_exponentiation --> n_matrix_exponentiation
  n_dynamic_programming --> n_matrix_exponentiation
  n_bitmask_dp --> n_profile_dp
  n_interval_dp --> n_knuth_optimization
  n_prefix_sum --> n_knuth_optimization
  n_dynamic_programming --> n_monotone_deque_dp
  n_sliding_window --> n_monotone_deque_dp
  n_bitmask_dp --> n_submask_partition
  n_fermat_little_theorem --> n_miller_rabin
  n_fast_exponentiation --> n_miller_rabin
  n_miller_rabin --> n_pollard_rho
  n_euclidean_algorithm --> n_pollard_rho
  n_fast_exponentiation --> n_fft_ntt
  n_modular_inverse --> n_fft_ntt
  n_divide_and_conquer --> n_fft_ntt
  n_euler_phi --> n_mobius_inversion
  n_sieve_of_eratosthenes --> n_mobius_inversion
  n_divisor_sieve --> n_mobius_inversion
  n_ncr_mod --> n_lucas_theorem
  n_chinese_remainder_theorem --> n_lucas_theorem
  n_fermat_little_theorem --> n_lucas_theorem
  n_euler_phi --> n_burnside_lemma
  n_permutations_and_combinations --> n_burnside_lemma
  n_modular_inverse --> n_burnside_lemma
  n_meet_in_the_middle --> n_discrete_logarithm
  n_modular_inverse --> n_discrete_logarithm
  n_euler_phi --> n_primitive_root
  n_pollard_rho --> n_primitive_root
  n_divisor_sieve --> n_dirichlet_hyperbola
  n_fermat_little_theorem --> n_tonelli_shanks
  n_primitive_root --> n_tonelli_shanks
  n_primitive_root --> n_pohlig_hellman
  n_discrete_logarithm --> n_pohlig_hellman
  n_chinese_remainder_theorem --> n_pohlig_hellman
  n_subset_zeta_transform --> n_walsh_hadamard
  n_gaussian_elimination --> n_modular_elimination
  n_modular_inverse --> n_modular_elimination
  n_segment_tree --> n_heavy_light_decomposition
  n_lazy_propagation --> n_heavy_light_decomposition
  n_fenwick_tree --> n_heavy_light_decomposition
  n_lca --> n_heavy_light_decomposition
  n_tree_dp --> n_heavy_light_decomposition
  n_tree_dp --> n_centroid_decomposition
  n_dfs --> n_centroid_decomposition
  n_bfs --> n_centroid_decomposition
  n_divide_and_conquer --> n_centroid_decomposition
  n_two_pointers --> n_centroid_decomposition
  n_small_to_large --> n_dsu_on_tree
  n_subtree_flattening --> n_dsu_on_tree
  n_lca --> n_virtual_tree
  n_subtree_flattening --> n_virtual_tree
  n_segment_tree --> n_persistent_segment_tree
  n_coordinate_compression --> n_persistent_segment_tree
  n_prefix_sum --> n_persistent_segment_tree
  n_segment_tree --> n_merge_sort_tree
  n_binary_search --> n_merge_sort_tree
  n_lower_upper_bound --> n_merge_sort_tree
  n_sort_with_key --> n_merge_sort_tree
  n_coordinate_compression --> n_wavelet_tree
  n_prefix_sum --> n_wavelet_tree
  n_bitwise_operators --> n_wavelet_tree
  n_convex_hull_trick --> n_li_chao_tree
  n_segment_tree --> n_li_chao_tree
  n_divide_and_conquer --> n_li_chao_tree
  n_binary_search_tree --> n_treap
  n_lazy_propagation --> n_treap
  n_divide_and_conquer --> n_treap
  n_binary_search_tree --> n_splay_tree
  n_lazy_propagation --> n_splay_tree
  n_parametric_search --> n_parallel_binary_search
  n_union_find --> n_parallel_binary_search
  n_bitwise_operators --> n_xor_basis
  n_bitmask --> n_xor_basis
  n_segment_tree --> n_segment_tree_2d
  n_two_dimensional_prefix_sum --> n_segment_tree_2d
  n_lazy_propagation --> n_segment_tree_beats
  n_sparse_segment_tree --> n_segment_tree_merge
  n_tree_dp --> n_segment_tree_merge
  n_dinic --> n_bounded_circulation
  n_dinic --> n_min_cost_max_flow
  n_bellman_ford --> n_min_cost_max_flow
  n_dijkstra --> n_min_cost_max_flow
  n_bipartite_matching --> n_min_cost_max_flow
  n_bipartite_matching --> n_hungarian_algorithm
  n_dijkstra --> n_hungarian_algorithm
  n_min_cost_max_flow --> n_hungarian_algorithm
  n_bellman_ford --> n_johnson
  n_dijkstra --> n_johnson
  n_bounded_circulation --> n_min_cost_circulation
  n_min_cost_max_flow --> n_min_cost_circulation
  n_trie --> n_suffix_automaton
  n_kmp --> n_suffix_automaton
  n_suffix_array_lcp --> n_suffix_automaton
  n_manacher --> n_palindromic_tree
  n_trie --> n_palindromic_tree
  n_string_basics --> n_minimum_rotation
  n_kmp --> n_minimum_rotation
  n_rabin_karp --> n_exact_hash_matching
  n_kmp --> n_exact_hash_matching
  n_matrix_exponentiation --> n_kitamasa
  n_fast_exponentiation --> n_kitamasa
  n_bitwise_operators --> n_sprague_grundy
  n_dynamic_programming --> n_sprague_grundy
  n_parametric_search --> n_aliens_trick
  n_convex_hull_trick --> n_aliens_trick
  n_dynamic_programming --> n_aliens_trick
  n_ccw --> n_half_plane_intersection
  n_convex_hull --> n_half_plane_intersection
  n_segment_intersection --> n_half_plane_intersection
  n_bitmask --> n_subset_zeta_transform
  n_bitmask_dp --> n_subset_zeta_transform
  n_lucas_theorem --> n_subset_zeta_transform
  n_ccw --> n_minkowski_sum
  n_convex_hull --> n_minkowski_sum
  n_closest_pair --> n_kd_tree
  n_binary_search_tree --> n_kd_tree
  n_splay_tree --> n_link_cut_tree
  n_heavy_light_decomposition --> n_link_cut_tree
  n_lca --> n_link_cut_tree
  n_heavy_light_decomposition --> n_top_tree
  n_link_cut_tree --> n_top_tree
  n_tree_dp --> n_top_tree
  n_treap --> n_euler_tour_tree
  n_subtree_flattening --> n_euler_tour_tree
  n_top_tree --> n_dynamic_top_tree
  n_link_cut_tree --> n_dynamic_top_tree
  n_bipartite_matching --> n_blossom
  n_bfs --> n_blossom
  n_bipartite_matching --> n_matroid_intersection
  n_bellman_ford --> n_matroid_intersection
  n_union_find --> n_matroid_intersection
  n_blossom --> n_weighted_blossom
  n_hungarian_algorithm --> n_weighted_blossom
  n_matroid_intersection --> n_matroid_parity
  n_modular_elimination --> n_matroid_parity
  n_blossom --> n_micali_vazirani
  n_bipartite_matching --> n_micali_vazirani
  n_kitamasa --> n_berlekamp_massey
  n_modular_inverse --> n_berlekamp_massey
  n_matrix_exponentiation --> n_berlekamp_massey
  n_fft_ntt --> n_polynomial_operations
  n_modular_inverse --> n_polynomial_operations
  n_kitamasa --> n_polynomial_operations
  n_sieve_of_eratosthenes --> n_min_25_sieve
  n_euler_phi --> n_min_25_sieve
  n_mobius_inversion --> n_min_25_sieve
  n_min_25_sieve --> n_powerful_sieve
  n_dirichlet_hyperbola --> n_powerful_sieve
  n_polynomial_operations --> n_polynomial_composition
  n_polynomial_composition --> n_lagrange_inversion
  n_modular_inverse --> n_lagrange_inversion
  n_union_find --> n_offline_dynamic_connectivity
  n_segment_tree --> n_offline_dynamic_connectivity
  n_divide_and_conquer --> n_offline_dynamic_connectivity
  n_priority_queue --> n_slope_trick
  n_dynamic_programming --> n_slope_trick
  n_convex_hull_trick --> n_slope_trick
  n_divide_and_conquer_optimization --> n_smawk
  n_ccw --> n_delaunay_triangulation
  n_convex_hull --> n_delaunay_triangulation
  n_half_plane_intersection --> n_voronoi
  n_delaunay_triangulation --> n_voronoi
  n_convex_hull --> n_dynamic_convex_hull
  n_sqrt_decomposition --> n_dynamic_convex_hull
  n_suffix_array_lcp --> n_suffix_tree
  classDef lv0 fill:#d8f0d8,stroke:#555,color:#111
  class n_array,n_two_dimensional_array,n_string_basics,n_naive_prime_check,n_divisors_and_multiples,n_base_conversion,n_modular_arithmetic,n_brute_force,n_permutations_and_combinations,n_fast_io,n_time_complexity,n_simulation,n_string_processing,n_recursion_basics lv0
  classDef lv1 fill:#d6e6fb,stroke:#555,color:#111
  class n_stack,n_infix_parsing,n_queue,n_deque,n_linked_list,n_hash_table,n_priority_queue,n_set_and_dict,n_bubble_sort,n_selection_sort,n_insertion_sort,n_merge_sort,n_quick_sort,n_heap_sort,n_sort_with_key,n_binary_search,n_lower_upper_bound,n_prefix_sum,n_two_dimensional_prefix_sum,n_two_pointers,n_two_dimensional_difference_array,n_graph,n_tree,n_dfs,n_bfs,n_tree_traversal,n_grid_search,n_connected_components,n_synchronous_grid,n_multi_source_bfs,n_path_reconstruction,n_euclidean_algorithm,n_relatively_prime,n_sieve_of_eratosthenes,n_prime_factorization,n_divisor_sieve,n_pigeonhole,n_greedy,n_backtracking,n_dynamic_programming,n_greedy_patterns,n_dp_practice,n_parity_invariant,n_tower_of_hanoi,n_bitwise_operators,n_bitmask lv1
  classDef lv2 fill:#fdf0c4,stroke:#555,color:#111
  class n_dijkstra,n_bellman_ford,n_floyd_warshall,n_zero_one_bfs,n_state_space_bfs,n_union_find,n_topological_sort,n_kruskal,n_prim,n_bipartite_graph,n_functional_graph,n_eulerian_trail,n_permutation_cycles,n_cycle_skipping,n_binary_search_tree,n_tree_dp,n_tree_diameter,n_rerooting,n_knapsack,n_lis,n_lcs,n_interval_dp,n_bitmask_dp,n_lexicographic_unranking,n_game_dp,n_bitset_dp,n_basic_probability,n_divide_and_conquer,n_fast_exponentiation,n_euler_phi,n_fermat_little_theorem,n_modular_inverse,n_ncr_mod,n_inclusion_exclusion,n_stars_and_bars,n_kmp,n_rabin_karp,n_trie,n_parametric_search,n_monotonic_stack,n_sliding_window,n_coordinate_compression,n_sweeping,n_numerical_search,n_interval_events,n_constructive_algorithms,n_deadline_scheduling,n_weighted_interval_scheduling lv2
  classDef lv3 fill:#fbd9c8,stroke:#555,color:#111
  class n_fenwick_tree,n_segment_tree,n_lazy_propagation,n_sparse_table,n_sparse_segment_tree,n_extended_euclidean_algorithm,n_chinese_remainder_theorem,n_gaussian_elimination,n_lca,n_scc,n_two_sat,n_articulation_and_bridges,n_dinic,n_bipartite_matching,n_subtree_flattening,n_weighted_union_find,n_state_space_dijkstra,n_small_to_large,n_vertex_biconnected_components,n_block_cut_tree,n_kth_shortest_walk,n_replacement_paths,n_difference_constraints,n_shortest_path_count,n_ccw,n_segment_intersection,n_convex_hull,n_closest_pair,n_rectangle_union_sweep,n_calipers_width,n_z_algorithm,n_manacher,n_aho_corasick,n_suffix_array_lcp,n_binary_trie,n_mos_algorithm,n_sqrt_decomposition,n_meet_in_the_middle,n_offline_sorting_queries,n_last_occurrence_queries,n_digit_dp,n_expected_value_dp,n_divide_and_conquer_optimization,n_convex_hull_trick,n_matrix_exponentiation,n_profile_dp,n_knuth_optimization,n_monotone_deque_dp,n_submask_partition lv3
  classDef lv4 fill:#f2d0ee,stroke:#555,color:#111
  class n_miller_rabin,n_pollard_rho,n_fft_ntt,n_mobius_inversion,n_lucas_theorem,n_burnside_lemma,n_discrete_logarithm,n_primitive_root,n_dirichlet_hyperbola,n_tonelli_shanks,n_pohlig_hellman,n_walsh_hadamard,n_modular_elimination,n_heavy_light_decomposition,n_centroid_decomposition,n_dsu_on_tree,n_virtual_tree,n_persistent_segment_tree,n_merge_sort_tree,n_wavelet_tree,n_li_chao_tree,n_treap,n_splay_tree,n_parallel_binary_search,n_xor_basis,n_segment_tree_2d,n_segment_tree_beats,n_segment_tree_merge,n_bounded_circulation,n_min_cost_max_flow,n_hungarian_algorithm,n_johnson,n_min_cost_circulation,n_suffix_automaton,n_palindromic_tree,n_minimum_rotation,n_exact_hash_matching,n_kitamasa,n_sprague_grundy,n_aliens_trick,n_half_plane_intersection,n_subset_zeta_transform,n_minkowski_sum,n_kd_tree lv4
  classDef lv5 fill:#e0e0e0,stroke:#555,color:#111
  class n_link_cut_tree,n_top_tree,n_euler_tour_tree,n_dynamic_top_tree,n_blossom,n_matroid_intersection,n_weighted_blossom,n_matroid_parity,n_micali_vazirani,n_berlekamp_massey,n_polynomial_operations,n_min_25_sieve,n_powerful_sieve,n_polynomial_composition,n_lagrange_inversion,n_offline_dynamic_connectivity,n_slope_trick,n_smawk,n_delaunay_triangulation,n_voronoi,n_dynamic_convex_hull,n_suffix_tree lv5
```

색상: Lv0 초록 · Lv1 파랑 · Lv2 노랑 · Lv3 주황 · Lv4 보라 · Lv5 회색
<!-- GRAPH:END -->

## Lv0 · 입문 (Bronze)

**01-data-structures**
- [x] [배열](lv0-basics/01-data-structures/array/), [2차원 배열](lv0-basics/01-data-structures/two-dimensional-array/), [문자열 기초](lv0-basics/01-data-structures/string-basics/)

**02-number-theory**
- [x] [단순 소수 판별](lv0-basics/02-number-theory/naive-prime-check/), [약수와 배수](lv0-basics/02-number-theory/divisors-and-multiples/), [진법 변환](lv0-basics/02-number-theory/base-conversion/), [나머지 연산](lv0-basics/02-number-theory/modular-arithmetic/)

**03-brute-force**
- [x] [브루트 포스](lv0-basics/03-brute-force/brute-force/), [순열과 조합 나열](lv0-basics/03-brute-force/permutations-and-combinations/)

**04-io-and-complexity**
- [x] [빠른 입출력](lv0-basics/04-io-and-complexity/fast-io/), [시간 복잡도와 빅오](lv0-basics/04-io-and-complexity/time-complexity/)

**05-implementation**
- [x] [구현·시뮬레이션](lv0-basics/05-implementation/simulation/), [문자열 처리](lv0-basics/05-implementation/string-processing/)

**06-recursion**
- [x] [재귀 함수의 구조](lv0-basics/06-recursion/recursion-basics/)

## Lv1 · 기초 (Silver)

**01-data-structures**
- [x] [스택](lv1-elementary/01-data-structures/stack/), [큐](lv1-elementary/01-data-structures/queue/), [덱](lv1-elementary/01-data-structures/deque/), [연결 리스트](lv1-elementary/01-data-structures/linked-list/), [해시 테이블](lv1-elementary/01-data-structures/hash-table/), [Priority Queue (우선순위 큐)와 힙](lv1-elementary/01-data-structures/priority-queue/), [집합과 딕셔너리 활용](lv1-elementary/01-data-structures/set-and-dict/), [중위 표기식 파싱](lv1-elementary/01-data-structures/infix-parsing/)

**02-sorting**
- [x] [버블 정렬](lv1-elementary/02-sorting/bubble-sort/), [선택 정렬](lv1-elementary/02-sorting/selection-sort/), [삽입 정렬](lv1-elementary/02-sorting/insertion-sort/), [병합 정렬](lv1-elementary/02-sorting/merge-sort/), [퀵 정렬](lv1-elementary/02-sorting/quick-sort/), [힙 정렬](lv1-elementary/02-sorting/heap-sort/), [정렬 활용](lv1-elementary/02-sorting/sort-with-key/)

**03-binary-search**
- [x] [이분 탐색](lv1-elementary/03-binary-search/binary-search/), [하한과 상한](lv1-elementary/03-binary-search/lower-upper-bound/)

**04-range-techniques**
- [x] [누적 합](lv1-elementary/04-range-techniques/prefix-sum/), [2차원 누적 합](lv1-elementary/04-range-techniques/two-dimensional-prefix-sum/), [투 포인터](lv1-elementary/04-range-techniques/two-pointers/), [2차원 차분 배열](lv1-elementary/04-range-techniques/two-dimensional-difference-array/)

**05-graph-basics**
- [x] [그래프](lv1-elementary/05-graph-basics/graph/), [트리](lv1-elementary/05-graph-basics/tree/), [깊이 우선 탐색](lv1-elementary/05-graph-basics/dfs/), [너비 우선 탐색](lv1-elementary/05-graph-basics/bfs/), [트리 순회](lv1-elementary/05-graph-basics/tree-traversal/), [격자 탐색](lv1-elementary/05-graph-basics/grid-search/), [연결 요소](lv1-elementary/05-graph-basics/connected-components/), [격자의 동시 갱신](lv1-elementary/05-graph-basics/synchronous-grid/), [다중 시작점 BFS와 위험 확산](lv1-elementary/05-graph-basics/multi-source-bfs/), [최단 경로와 선택 복원](lv1-elementary/05-graph-basics/path-reconstruction/)

**06-number-theory**
- [x] [유클리드 호제법](lv1-elementary/06-number-theory/euclidean-algorithm/), [서로소](lv1-elementary/06-number-theory/relatively-prime/), [에라토스테네스의 체](lv1-elementary/06-number-theory/sieve-of-eratosthenes/), [소인수분해](lv1-elementary/06-number-theory/prime-factorization/), [약수 체](lv1-elementary/06-number-theory/divisor-sieve/), [비둘기집 원리와 배수 구간](lv1-elementary/06-number-theory/pigeonhole/)

**07-algorithm-paradigms**
- [x] [그리디 알고리즘](lv1-elementary/07-algorithm-paradigms/greedy/), [백트래킹](lv1-elementary/07-algorithm-paradigms/backtracking/), [다이나믹 프로그래밍](lv1-elementary/07-algorithm-paradigms/dynamic-programming/), [대표 그리디 유형](lv1-elementary/07-algorithm-paradigms/greedy-patterns/), [1차원·2차원 DP 연습](lv1-elementary/07-algorithm-paradigms/dp-practice/), [불변량과 홀짝성](lv1-elementary/07-algorithm-paradigms/parity-invariant/)

**08-recursion**
- [x] [하노이의 탑](lv1-elementary/08-recursion/tower-of-hanoi/)

**09-bit-manipulation**
- [x] [비트 연산자](lv1-elementary/09-bit-manipulation/bitwise-operators/), [비트마스킹](lv1-elementary/09-bit-manipulation/bitmask/)

## Lv2 · 중급 (Gold)

**01-shortest-path**
- [x] [다익스트라 알고리즘](lv2-intermediate/01-shortest-path/dijkstra/), [벨만-포드 알고리즘](lv2-intermediate/01-shortest-path/bellman-ford/), [플로이드-워셜 알고리즘](lv2-intermediate/01-shortest-path/floyd-warshall/), [0-1 너비 우선 탐색](lv2-intermediate/01-shortest-path/zero-one-bfs/), [상태 공간 BFS](lv2-intermediate/01-shortest-path/state-space-bfs/)

**02-graph-algorithms**
- [x] [유니온 파인드](lv2-intermediate/02-graph-algorithms/union-find/), [위상 정렬](lv2-intermediate/02-graph-algorithms/topological-sort/), [크루스칼 알고리즘](lv2-intermediate/02-graph-algorithms/kruskal/), [프림 알고리즘](lv2-intermediate/02-graph-algorithms/prim/), [이분 그래프](lv2-intermediate/02-graph-algorithms/bipartite-graph/), [함수 그래프와 반복 합성](lv2-intermediate/02-graph-algorithms/functional-graph/), [오일러 경로와 회로](lv2-intermediate/02-graph-algorithms/eulerian-trail/), [순열의 사이클 분해](lv2-intermediate/02-graph-algorithms/permutation-cycles/), [시뮬레이션 주기 건너뛰기](lv2-intermediate/02-graph-algorithms/cycle-skipping/)

**03-trees**
- [x] [이진 탐색 트리](lv2-intermediate/03-trees/binary-search-tree/), [트리 DP](lv2-intermediate/03-trees/tree-dp/), [트리의 지름](lv2-intermediate/03-trees/tree-diameter/), [리루팅](lv2-intermediate/03-trees/rerooting/)

**04-dynamic-programming**
- [x] [배낭 문제](lv2-intermediate/04-dynamic-programming/knapsack/), [가장 긴 증가하는 부분 수열](lv2-intermediate/04-dynamic-programming/lis/), [LCS (최장 공통 부분 수열)와 편집 거리](lv2-intermediate/04-dynamic-programming/lcs/), [구간 DP](lv2-intermediate/04-dynamic-programming/interval-dp/), [비트마스크 DP](lv2-intermediate/04-dynamic-programming/bitmask-dp/), [사전순 K번째 답 복원](lv2-intermediate/04-dynamic-programming/lexicographic-unranking/), [두 사람의 최선 전략과 게임 DP](lv2-intermediate/04-dynamic-programming/game-dp/), [비트셋 DP](lv2-intermediate/04-dynamic-programming/bitset-dp/), [조건부 확률과 기댓값](lv2-intermediate/04-dynamic-programming/basic-probability/)

**05-divide-and-conquer**
- [x] [분할 정복](lv2-intermediate/05-divide-and-conquer/divide-and-conquer/), [빠른 거듭제곱](lv2-intermediate/05-divide-and-conquer/fast-exponentiation/)

**06-number-theory**
- [x] [오일러 피 함수](lv2-intermediate/06-number-theory/euler-phi/), [페르마의 소정리](lv2-intermediate/06-number-theory/fermat-little-theorem/), [모듈러 역원](lv2-intermediate/06-number-theory/modular-inverse/), [조합 mod 소수](lv2-intermediate/06-number-theory/ncr-mod/), [포함배제 원리](lv2-intermediate/06-number-theory/inclusion-exclusion/), [중복순열과 중복조합](lv2-intermediate/06-number-theory/stars-and-bars/)

**07-strings**
- [x] [KMP 알고리즘](lv2-intermediate/07-strings/kmp/), [라빈-카프 알고리즘](lv2-intermediate/07-strings/rabin-karp/), [트라이](lv2-intermediate/07-strings/trie/)

**08-search-techniques**
- [x] [매개변수 탐색](lv2-intermediate/08-search-techniques/parametric-search/), [모노톤 스택](lv2-intermediate/08-search-techniques/monotonic-stack/), [슬라이딩 윈도우](lv2-intermediate/08-search-techniques/sliding-window/), [좌표 압축](lv2-intermediate/08-search-techniques/coordinate-compression/), [스위핑](lv2-intermediate/08-search-techniques/sweeping/), [수치 탐색과 오차](lv2-intermediate/08-search-techniques/numerical-search/), [구간 분할과 좌표 이벤트](lv2-intermediate/08-search-techniques/interval-events/)

**09-problem-construction**
- [x] [구성 알고리즘](lv2-intermediate/09-problem-construction/constructive-algorithms/), [마감시간과 보상 최적화](lv2-intermediate/09-problem-construction/deadline-scheduling/), [가중 구간 스케줄링](lv2-intermediate/09-problem-construction/weighted-interval-scheduling/)

## Lv3 · 고급 (Platinum)

**01-range-query-structures**
- [x] [펜윅 트리](lv3-advanced/01-range-query-structures/fenwick-tree/), [세그먼트 트리](lv3-advanced/01-range-query-structures/segment-tree/), [느리게 갱신되는 세그먼트 트리](lv3-advanced/01-range-query-structures/lazy-propagation/), [희소 배열](lv3-advanced/01-range-query-structures/sparse-table/), [희소 세그먼트 트리](lv3-advanced/01-range-query-structures/sparse-segment-tree/)

**02-number-theory**
- [x] [확장 유클리드 호제법](lv3-advanced/02-number-theory/extended-euclidean-algorithm/), [중국인의 나머지 정리](lv3-advanced/02-number-theory/chinese-remainder-theorem/), [가우스 소거와 랭크](lv3-advanced/02-number-theory/gaussian-elimination/)

**03-graph-advanced**
- [x] [최소 공통 조상](lv3-advanced/03-graph-advanced/lca/), [강한 연결 요소](lv3-advanced/03-graph-advanced/scc/), [2-SAT](lv3-advanced/03-graph-advanced/two-sat/), [단절점과 단절선](lv3-advanced/03-graph-advanced/articulation-and-bridges/), [디닉 알고리즘](lv3-advanced/03-graph-advanced/dinic/), [이분 매칭](lv3-advanced/03-graph-advanced/bipartite-matching/), [서브트리 평탄화](lv3-advanced/03-graph-advanced/subtree-flattening/), [가중 유니온 파인드](lv3-advanced/03-graph-advanced/weighted-union-find/), [상태 확장 다익스트라](lv3-advanced/03-graph-advanced/state-space-dijkstra/), [작은 집합을 큰 집합에 합치기](lv3-advanced/03-graph-advanced/small-to-large/), [정점 이중 연결 요소](lv3-advanced/03-graph-advanced/vertex-biconnected-components/), [블록-단절점 트리](lv3-advanced/03-graph-advanced/block-cut-tree/), [K번째 최단 경로](lv3-advanced/03-graph-advanced/kth-shortest-walk/), [간선 차단과 대체 경로](lv3-advanced/03-graph-advanced/replacement-paths/), [차분 제약 시스템](lv3-advanced/03-graph-advanced/difference-constraints/), [최단 경로 개수와 DAG 전파](lv3-advanced/03-graph-advanced/shortest-path-count/)

**04-geometry**
- [x] [CCW (반시계 판정)와 외적](lv3-advanced/04-geometry/ccw/), [선분 교차](lv3-advanced/04-geometry/segment-intersection/), [볼록 껍질](lv3-advanced/04-geometry/convex-hull/), [최근접 점 쌍](lv3-advanced/04-geometry/closest-pair/), [스위핑으로 구하는 직사각형 합집합 넓이](lv3-advanced/04-geometry/rectangle-union-sweep/), [회전하는 캘리퍼스와 최소 폭](lv3-advanced/04-geometry/calipers-width/)

**05-strings-advanced**
- [x] [Z 알고리즘](lv3-advanced/05-strings-advanced/z-algorithm/), [매내처 알고리즘](lv3-advanced/05-strings-advanced/manacher/), [아호-코라식](lv3-advanced/05-strings-advanced/aho-corasick/), [접미사 배열과 LCP 배열](lv3-advanced/05-strings-advanced/suffix-array-lcp/), [삭제 가능한 이진 트라이](lv3-advanced/05-strings-advanced/binary-trie/)

**06-query-techniques**
- [x] [모스 알고리즘](lv3-advanced/06-query-techniques/mos-algorithm/), [제곱근 분할](lv3-advanced/06-query-techniques/sqrt-decomposition/), [중간에서 만나기](lv3-advanced/06-query-techniques/meet-in-the-middle/), [오프라인 정렬 쿼리](lv3-advanced/06-query-techniques/offline-sorting-queries/), [마지막 등장 위치 쿼리](lv3-advanced/06-query-techniques/last-occurrence-queries/)

**07-dp-advanced**
- [x] [자릿수 DP](lv3-advanced/07-dp-advanced/digit-dp/), [기댓값 DP](lv3-advanced/07-dp-advanced/expected-value-dp/), [분할 정복 최적화](lv3-advanced/07-dp-advanced/divide-and-conquer-optimization/), [볼록 껍질 트릭](lv3-advanced/07-dp-advanced/convex-hull-trick/), [행렬 거듭제곱](lv3-advanced/07-dp-advanced/matrix-exponentiation/), [프로필 DP](lv3-advanced/07-dp-advanced/profile-dp/), [크누스 최적화](lv3-advanced/07-dp-advanced/knuth-optimization/), [단조 덱 DP](lv3-advanced/07-dp-advanced/monotone-deque-dp/), [부분집합 분할 DP와 3ⁿ 전이](lv3-advanced/07-dp-advanced/submask-partition/)

## Lv4 · 최상급 (Diamond)

**01-number-theory**
- [x] [밀러-라빈 소수 판정법](lv4-expert/01-number-theory/miller-rabin/), [폴라드 로](lv4-expert/01-number-theory/pollard-rho/), [고속 푸리에 변환](lv4-expert/01-number-theory/fft-ntt/), [뫼비우스 반전](lv4-expert/01-number-theory/mobius-inversion/), [뤼카 정리와 이항 계수의 일반화](lv4-expert/01-number-theory/lucas-theorem/), [번사이드 보조정리](lv4-expert/01-number-theory/burnside-lemma/), [이산 로그](lv4-expert/01-number-theory/discrete-logarithm/), [원시근](lv4-expert/01-number-theory/primitive-root/), [디리클레 쌍곡선 방법](lv4-expert/01-number-theory/dirichlet-hyperbola/), [톤넬리–섕크스](lv4-expert/01-number-theory/tonelli-shanks/), [폴리그–헬먼 이산 로그](lv4-expert/01-number-theory/pohlig-hellman/), [월시–하다마르 변환과 XOR 합성곱](lv4-expert/01-number-theory/walsh-hadamard/), [소수 법 가우스 소거](lv4-expert/01-number-theory/modular-elimination/)

**02-tree-decomposition**
- [x] [헤비-라이트 분할](lv4-expert/02-tree-decomposition/heavy-light-decomposition/), [센트로이드 분해](lv4-expert/02-tree-decomposition/centroid-decomposition/), [DSU on Tree와 빈도 바구니](lv4-expert/02-tree-decomposition/dsu-on-tree/), [가상 트리와 거리 합](lv4-expert/02-tree-decomposition/virtual-tree/)

**03-advanced-data-structures**
- [x] [퍼시스턴트 세그먼트 트리](lv4-expert/03-advanced-data-structures/persistent-segment-tree/), [머지 소트 트리](lv4-expert/03-advanced-data-structures/merge-sort-tree/), [웨이블릿 트리](lv4-expert/03-advanced-data-structures/wavelet-tree/), [리 차오 트리 심화](lv4-expert/03-advanced-data-structures/li-chao-tree/), [트립](lv4-expert/03-advanced-data-structures/treap/), [스플레이 트리](lv4-expert/03-advanced-data-structures/splay-tree/), [병렬 이분 탐색](lv4-expert/03-advanced-data-structures/parallel-binary-search/), [XOR 선형 기저](lv4-expert/03-advanced-data-structures/xor-basis/), [2차원 세그먼트 트리](lv4-expert/03-advanced-data-structures/segment-tree-2d/), [세그먼트 트리 비츠](lv4-expert/03-advanced-data-structures/segment-tree-beats/), [동적 세그먼트 트리 병합](lv4-expert/03-advanced-data-structures/segment-tree-merge/)

**04-flow-matching**
- [x] [최소 비용 최대 유량](lv4-expert/04-flow-matching/min-cost-max-flow/), [헝가리안 알고리즘](lv4-expert/04-flow-matching/hungarian-algorithm/), [하한과 상한이 있는 순환 유량](lv4-expert/04-flow-matching/bounded-circulation/), [존슨 알고리즘](lv4-expert/04-flow-matching/johnson/), [최소 비용 순환 유량](lv4-expert/04-flow-matching/min-cost-circulation/)

**05-strings**
- [x] [접미사 자동자](lv4-expert/05-strings/suffix-automaton/), [회문 트리](lv4-expert/05-strings/palindromic-tree/), [최소 순환 이동](lv4-expert/05-strings/minimum-rotation/), [해시 충돌과 결정적 문자열 검증](lv4-expert/05-strings/exact-hash-matching/)

**06-misc**
- [x] [키타마사](lv4-expert/06-misc/kitamasa/), [스프라그-그런디 정리](lv4-expert/06-misc/sprague-grundy/), [에일리언 트릭](lv4-expert/06-misc/aliens-trick/), [반평면 교집합](lv4-expert/06-misc/half-plane-intersection/), [부분집합 제타 변환과 SOS DP](lv4-expert/06-misc/subset-zeta-transform/)

**07-geometry**
- [x] [볼록 다각형의 민코프스키 합](lv4-expert/07-geometry/minkowski-sum/), [KD 트리](lv4-expert/07-geometry/kd-tree/)

## Lv5 · 마스터 (Ruby)

**01-dynamic-trees**
- [x] [링크-컷 트리](lv5-master/01-dynamic-trees/link-cut-tree/), [탑 트리](lv5-master/01-dynamic-trees/top-tree/), [오일러 투어 트리](lv5-master/01-dynamic-trees/euler-tour-tree/), [동적 탑 트리와 연결 성분의 지름](lv5-master/01-dynamic-trees/dynamic-top-tree/)

**02-matching-matroid**
- [x] [블로섬 알고리즘](lv5-master/02-matching-matroid/blossom/), [매트로이드 교집합](lv5-master/02-matching-matroid/matroid-intersection/), [가중 블로섬](lv5-master/02-matching-matroid/weighted-blossom/), [선형 매트로이드 패리티](lv5-master/02-matching-matroid/matroid-parity/), [Micali–Vazirani의 최단 증가 경로 단계](lv5-master/02-matching-matroid/micali-vazirani/)

**03-algebra**
- [x] [벌레캠프–매시](lv5-master/03-algebra/berlekamp-massey/), [다항식 연산](lv5-master/03-algebra/polynomial-operations/), [민-25 체](lv5-master/03-algebra/min-25-sieve/), [파워풀 수 체](lv5-master/03-algebra/powerful-sieve/), [다항식 합성과 블록 분할](lv5-master/03-algebra/polynomial-composition/), [라그랑주 역전과 합성 역함수](lv5-master/03-algebra/lagrange-inversion/)

**04-offline-dynamic**
- [x] [오프라인 동적 연결성](lv5-master/04-offline-dynamic/offline-dynamic-connectivity/), [기울기 트릭](lv5-master/04-offline-dynamic/slope-trick/), [SMAWK와 완전 단조 행렬](lv5-master/04-offline-dynamic/smawk/)

**05-geometry**
- [x] [델로네 삼각분할](lv5-master/05-geometry/delaunay-triangulation/), [보로노이 다이어그램과 영역 절단](lv5-master/05-geometry/voronoi/), [삽입·삭제가 있는 동적 볼록 껍질](lv5-master/05-geometry/dynamic-convex-hull/)

**06-strings**
- [x] 문자열 인덱스, [접미사 트리의 간선 압축](lv5-master/06-strings/suffix-tree/)

## 교재 보강 우선순위

### 교재 1판 집필 계획

이번 판에서 단원 사이를 잇는 여덟 개념을 독립 단원으로 집필했습니다. 필요한 선수 개념과 함께 읽으면 새 기법이 어떤 반복 작업을 줄이는지 비교할 수 있습니다.

| 먼저 익힐 내용 | 이어 읽을 단원 | 손으로 검산할 질문 |
|---|---|---|
| 연결 리스트의 순환 탐지, 그래프 탐색 | [함수 그래프와 반복 합성](lv2-intermediate/02-graph-algorithms/functional-graph/) · [오일러 경로와 회로](lv2-intermediate/02-graph-algorithms/eulerian-trail/) | 이전 탐색에서 처리한 사이클로 새 경로가 들어가면 누가 순환에 속하는가? 모든 차수가 짝수인 두 삼각형이 서로 떨어져 있으면 한 회로로 돌 수 있는가? |
| 최대공약수, 부분집합 | [포함배제](lv2-intermediate/06-number-theory/inclusion-exclusion/) | 1부터 30까지 2·3·5 중 하나의 배수인 수를 직접 세었을 때와 결과가 같은가? |
| 트리 DP, 비트마스크 DP | [리루팅](lv2-intermediate/03-trees/rerooting/) · [프로필 DP](lv3-advanced/07-dp-advanced/profile-dp/) | 작은 트리에서 루트를 하나씩 바꿔 다시 푼 값과 일치하는가? 타일로 처음 빈 칸을 덮는 두 방향이 서로 다른 상태로 이어지는가? |
| 구간 DP와 구간 합 | [크누스 최적화](lv3-advanced/07-dp-advanced/knuth-optimization/) | 파일 크기가 같은 경우에도 세제곱 풀이와 모든 구간의 비용이 일치하는가? |
| 분할 정복, 매개변수 탐색·유니온 파인드 | [최근접 점 쌍](lv3-advanced/04-geometry/closest-pair/) · [병렬 이분 탐색](lv4-expert/03-advanced-data-structures/parallel-binary-search/) | 분할선 양옆의 두 점이 최근접일 때 찾아내는가? 연결된 최초 시점을 몰라도 여러 질의가 같은 갱신 과정을 공유할 수 있는가? |

### 문제 모델링과 자료구조 응용

처음에는 스택, BFS, 완전 탐색을 배운 뒤 아래 세 단원을 순서대로 풀어 보세요. 각 문제에서 계산 결과를 바꾸는 정보가 무엇인지 손으로 확인할 수 있습니다.

1. **수식의 순서 정하기**. `A-B-C`와 `A-(B-C)`를 후위 표기식으로 바꿔 보세요. 둘의 출력이 처음 달라지는 순간에 어떤 연산자가 스택에 남아 있나요? [중위 표기식 파싱](lv1-elementary/01-data-structures/infix-parsing/)
2. **방문 상태 정하기**. 같은 칸에 두 번 도착했을 때, 한 경로에서만 벽을 한 번 더 부술 수 있다면 이후에 갈 수 있는 곳도 달라집니다. 두 경로를 구별하는 방문 키를 써 보세요. [상태 공간 BFS](lv2-intermediate/01-shortest-path/state-space-bfs/)
3. **조건을 만족하는 답 만들기**. 길이가 4인 `ABAB`에는 앞의 A와 뒤의 B로 만드는 쌍이 3개 있습니다. 0개부터 최대 몇 개까지 가능한지 구하고, 그 사이의 모든 개수에 대해 답을 하나씩 만드는 규칙을 설명해 보세요. [구성 알고리즘](lv2-intermediate/09-problem-construction/constructive-algorithms/)

| 익힌 개념 | 다음에 풀 질문 | 이어 읽을 단원 |
|---|---|---|
| 이분 탐색 | 방정식의 근을 좁힐 때 어느 쪽을 버릴 수 있는가? 볼록한 정수 함수의 최솟값이 두 곳에서 같으면 어떤 점을 반환하는가? | [수치 탐색과 오차](lv2-intermediate/08-search-techniques/numerical-search/) |
| DFS와 펜윅 트리 | 한 직원과 모든 부하 직원에게 같은 값을 더하려면 배열의 어느 구간을 갱신해야 하는가? | [서브트리 평탄화](lv3-advanced/03-graph-advanced/subtree-flattening/) |
| 유니온 파인드 | `B−A=4`, `C−B=−7`일 때 두 집합을 어느 방향으로 합쳐도 `C−A=−3`을 복원할 수 있는가? | [가중 유니온 파인드](lv3-advanced/03-graph-advanced/weighted-union-find/) |
| 좌표 압축·스위핑과 세그먼트 트리 | 겹치는 두 직사각형 중 하나가 끝나는 좌표에서 여전히 덮인 길이는 얼마인가? | [직사각형 합집합 넓이](lv3-advanced/04-geometry/rectangle-union-sweep/) |
| 비트 연산과 XOR | `1, 2, 4`에서 두 수를 골라 만들 수 있는 최대 XOR와 임의의 부분집합으로 만드는 최대 XOR는 각각 얼마인가? | [XOR 선형 기저](lv4-expert/03-advanced-data-structures/xor-basis/) |

### 시뮬레이션에서 상위권 문제까지

| 선수 개념 | 이어 읽을 단원 | 확인할 질문 |
|---|---|---|
| 격자 순회와 큐 | [격자의 동시 갱신](lv1-elementary/05-graph-basics/synchronous-grid/) → [다중 시작점 BFS와 위험 확산](lv1-elementary/05-graph-basics/multi-source-bfs/) | 한 번의 확산을 왼쪽부터 계산할 때와 오른쪽부터 계산할 때 결과가 같은가? 불과 사람이 같은 시각에 도착하는 칸은 들어갈 수 있는가? |
| 우선순위 큐와 그리디 | [마감시간과 보상 최적화](lv2-intermediate/09-problem-construction/deadline-scheduling/) | 마감이 오늘인 두 작업 중 하나를 빼야 한다면 무엇을 버려야 하는가? 내일이 마감인 작업도 오늘 할 수 있다는 점은 어떻게 이용하는가? |
| 경우의 수와 DP | [사전순 K번째 답 복원](lv2-intermediate/04-dynamic-programming/lexicographic-unranking/) | 첫 글자가 a인 답이 C개일 때, K=C와 K=C+1에서 어느 글자를 고르고 다음 순위로 무엇을 넘기는가? |
| 상태 공간 BFS와 다익스트라 | [상태 확장 다익스트라](lv3-advanced/03-graph-advanced/state-space-dijkstra/) | 같은 정점에서 더 비싸게 도착했지만 무료 포장 기회를 남긴 경로를 버려도 되는가? |
| 집합과 트리 순회 | [작은 집합을 큰 집합에 합치기](lv3-advanced/03-graph-advanced/small-to-large/) | 서브트리의 색을 합칠 때 어느 쪽 원소를 순회하는가? 같은 색이 양쪽에 있을 때는 무엇이 남는가? |

**Lv4 선택 연습**. 아래 두 예제를 종이에 푼 뒤 단원 구현과 대조해 보세요.

- 두 비트 마스크 00, 01, 10, 11의 빈도가 차례로 1, 2, 3, 4일 때, 각 마스크가 포함하는 부분마스크들의 빈도 합은 1, 3, 4, 10입니다. 첫 비트를 처리한 직후의 네 값을 적어 보세요. 변환이 끝난 뒤에는 비트 단계를 거꾸로 밟으며 덧셈을 뺄셈으로 바꿔 원래 빈도를 복원할 수 있습니다. [부분집합 제타 변환과 SOS DP](lv4-expert/06-misc/subset-zeta-transform/)
- `ababa`에서 서로 다른 회문은 `a, b, aba, bab, ababa`입니다. 겹친 등장까지 세면 `aba`가 두 번 나와 길이와 빈도의 곱이 6입니다. 각 위치에서 끝나는 가장 긴 회문에 먼저 한 표씩 줘 보세요. 문자열을 다 읽은 뒤 긴 회문부터 접미 링크로 표를 전달하면 각 회문의 등장 횟수가 됩니다. [회문 트리](lv4-expert/05-strings/palindromic-tree/)

### 조건을 바꿔 다시 풀기

같은 회의 목록도 목표가 바뀌면 선택이 달라집니다. 0~2시, 2~4시, 0~4시 회의의 가치가 각각 4, 4, 9라고 해 보세요. 개수로는 짧은 회의 두 개가 최적이고 가치로는 긴 회의 하나가 최적입니다. 끝나는 시각순으로 정렬한 뒤, 각 회의를 건너뛴 경우와 선택한 경우의 누적 가치를 표에 나란히 적어 보세요. [가중 구간 스케줄링](lv2-intermediate/09-problem-construction/weighted-interval-scheduling/)

| 이미 익힌 풀이 | 조건을 바꿔 풀어 볼 질문 | 이어 읽을 단원 |
|---|---|---|
| 직사각형의 합을 구하는 2차원 누적 합 | 큰 직사각형을 여러 번 칠하고 마지막 상태만 읽는다면, 한 번 칠할 때 어느 네 모서리에 변화량을 써야 할까? | [2차원 차분 배열](lv1-elementary/04-range-techniques/two-dimensional-difference-array/) |
| 양끝을 하나씩 줄이는 구간 DP | 남은 카드가 8, 15, 3, 7일 때 8과 7 중 어느 쪽을 먼저 가져가야 최선인가? 상대 차례로 바뀌면 점수 차의 기준은 어떻게 되는가? | [두 사람의 최선 전략과 게임 DP](lv2-intermediate/04-dynamic-programming/game-dp/) |
| 슬라이딩 윈도우 최댓값 | 점수가 모두 음수이고 적어도 한 칸을 밟아야 할 때, 새로 시작하는 선택과 전체 정답의 초깃값을 어떻게 구분할까? | [단조 덱 DP](lv3-advanced/07-dp-advanced/monotone-deque-dp/) |
| 디닉의 최대 유량 | 공급량이 3인 A에서 수요량이 3인 B로 보내야 한다. A→B 간선의 허용 범위가 1~4라면 하한을 먼저 배정한 뒤 얼마를 더 보내야 할까? | [하한과 상한이 있는 순환 유량](lv4-expert/04-flow-matching/bounded-circulation/) |
| 볼록 껍질과 외적 | 단위 정사각형 두 개에서 점을 하나씩 골라 더해 보자. 같은 방향의 두 변을 더한 결과는 두 사각형의 꼭짓점 쌍 16개를 모두 더해 얻은 볼록 껍질과 어떻게 대응하는가? | [볼록 다각형의 민코프스키 합](lv4-expert/07-geometry/minkowski-sum/) |

### 독학 경로와 평가

1. 각 레벨의 첫 페이지에서 선수 개념을 확인하고, 장 끝의 백준 문제를 풉니다. 예제와 결과가 다르면 직접 만든 가장 작은 입력으로 돌아가 상태를 한 단계씩 대조합니다.
2. 레벨별 복습에서는 힌트를 닫고 문제부터 풉니다. 풀이를 떠올린 단서와 처음 틀린 반례를 적고 결과를 확인하세요. [Lv0~5 종합 복습](docs/reference-guide.md#단원-이름을-가리고-푸는-종합-복습)
3. [실전 모의 대회](docs/mock-contests.md)에서 입문·기초, 기업 코딩 테스트, KOI, ICPC, 상위권 중 한 회를 골라 제한 시간 안에 풉니다. 다섯 회의 25문제에는 힌트와 해설을 별도로 실었습니다.
4. 마지막에는 각 단원에서 미리 연습하지 않은 대회 문제를 풉니다. 출처·연도, 적용할 개념, 문제에서 스스로 유도할 모델링은 평가 문서에서 대조할 수 있습니다. [기출 종합 평가](docs/contest-review.md)

선정한 기출 10문제 모두 풀이의 기본 알고리즘을 교재 안에서 찾을 수 있습니다. 예를 들어 기하 문제에서는 도형을 구간으로, 그래프와 DP를 결합하는 문제에서는 한 성분을 선택 가능한 인원수의 범위로 바꾸는 과정을 스스로 유도합니다. 풀이를 마친 뒤 평가 문서의 마지막 표와 비교하세요.

각 문제를 풀이의 주된 분야 하나로 세면 그래프·트리와 DP는 각각 2문제, 나머지 여섯 분야는 각각 1문제입니다. 선정한 열 문제에서 필요한 개념과 직접 도출할 아이디어를 점검한 결과입니다. 학습자가 어느 힌트에서 막히는지는 실제 독학 기록이 쌓이면 다음 판에 반영합니다.

### 분야별 심화 후보

- [x] 접미사 트리
- [x] 위상이 바뀌는 동적 탑 트리, 매트로이드 패리티, 마이칼리–바지라니 매칭
- [x] 디리클레 쌍곡선 방법, 파워풀 수 체
- [x] 볼록 껍질에서 [회전하는 캘리퍼스](lv3-advanced/04-geometry/calipers-width/)로, 문자열 트라이에서 [이진 트라이](lv3-advanced/05-strings-advanced/binary-trie/)로 이어지는 단원
- [ ] 실행 시간 제약이 큰 대회를 위한 C++ 참고 구현

## 진행 계획

1. **Phase 0 · 뼈대** — 레벨 구조, 문서 템플릿, 도구·CI, 기존 코드 이전 *(완료)*
2. **Phase 1 · 기준 샘플** — 다익스트라를 템플릿 전 항목(설명·구현·테스트·연습문제)으로 완성해 기준으로 삼기 *(완료)*
3. **Phase 2 · Lv0~1** — 기존 개념을 템플릿에 맞게 다시 쓰고, 빠진 주제 추가 *(완료)*
4. **Phase 3 · Lv2** *(완료)*
5. **Phase 4 · Lv3** *(완료)*
6. **Phase 5 · Lv4~5** *(완료)*
7. **Phase 6 · 선수 개념 보완과 종합 복습** — 새 단원 여덟 개, Lv0~5 종합 복습, 분야별 심화 경로와 기출 종합 평가를 반영했습니다.
8. **Phase 7 · 모델링과 자료구조 응용** — 수식 파싱과 상태 설계에서 출발해 수치 탐색, 트리 질의, 평면 스위핑, XOR 선형 기저까지 연결했습니다.
9. **Phase 8 · 격자·순위 복원·상위권 응용** — 격자 구현에서 가중 경로와 집합 병합까지 연결하고, Lv4에 마스크 변환과 회문별 빈도 집계를 추가했습니다.
10. **Phase 9 · 조건을 바꿔 다시 풀기** — 일정 선택, 직사각형 갱신, 게임·단조 덱 DP, 하한 유량, 볼록 다각형의 합을 여섯 단원으로 추가했습니다.
11. **Phase 10 · 탐색과 구조의 확장** — 비트셋 DP부터 오프라인 쿼리와 블록 분해, 이산 로그·원시근, 최소 회전, 2차원 탐색, 동적 숲·가중 매칭·삼각분할까지 열두 단원을 추가했습니다.

12. **Phase 11 · 독학 과정 확장** — Lv1~5의 40개 새 단원과 [수학 부록](docs/mathematics/)을 연결했습니다. [목표별 주간 학습 경로](docs/paths/)에서 출발해 [풀이 실습](docs/worked/), [단계별 그림](docs/visuals/), [오답 검산](docs/debugging.md)으로 복습합니다.

## 알려진 이슈 (기존 코드)

기존 코드를 이전하면서 확인했던 문제는 모두 해당 개념을 다시 쓰면서 고쳤습니다.

- 정렬 그룹: 퀵 정렬의 중복값 `RecursionError`, 힙 정렬의 자식 인덱스, 병합 정렬의 안정성
- [그래프](lv1-elementary/05-graph-basics/graph/): 인접 리스트 예제의 쉼표 누락
- [에라토스테네스의 체](lv1-elementary/06-number-theory/sieve-of-eratosthenes/): 시간 복잡도 `O(n log log n)`로 정정

각 개념의 `test_solution.py`가 같은 문제가 되돌아오지 않도록 막고 있습니다.

## 검증과 보강 이력

- 223개 단원에 백준 추천 1,051건(고유 문제 823개)을 수록했습니다. 기존 183개 단원 중 고유 문제가 없었던 14개에는 각각 새 문제를 배치했습니다. 신규 추천은 번호와 링크의 일치, 단원 내 중복 및 별도 평가와의 분리를 로컬에서 검사했습니다. 이 환경에서 백준과 solved.ac가 접속을 거부해 신규 문제의 제목과 조건은 원문 대조 전입니다.

- 이전 183개 단원판에는 실행 예제와 반례 실험을 각각 하나씩 실었습니다. 단원별 백준 추천은 707건이며 겹치는 번호를 합치면 569문제입니다. 이와 별도로 [모의 대회 5회](docs/mock-contests.md) 25문제를 편성해 단원 연습·레벨 복습·기출 종합 평가와 중복되지 않는지 검사합니다.
- 투 포인터의 빈 구간 처리와 에일리언 트릭의 큰 정수 비용 비교를 수정하고 두 입력을 회귀 테스트에 추가했습니다. 반복 DFS의 중복 스택과 접미사 배열의 검색 결과 정렬 비용도 설명에 반영했습니다.
- 새 단원 12개의 실행부는 직접 구성한 입력으로 확인했습니다. 가중 블로섬은 작은 그래프의 부분집합 DP 및 큰 그래프의 쌍대 상한과, 삼각분할은 외접원과 볼록 껍질 넓이로 대조했습니다. 이번 확장 때 백준 원문 접속은 네트워크에서 차단되어 새 링크의 실시간 응답과 온라인 채점은 확인하지 못했습니다.

- 조건을 바꿔 푸는 여섯 단원을 더해 171개 단원과 백준 추천 671건(서로 다른 문제 562개)을 수록했습니다. 새 단원의 추천 20건을 백준 원문과 대조했습니다. 대표 구현 6개에 공식 예제 입력 12개를 전달해 검산했고, 여러 유량 배치가 가능한 20135번은 간선별 한도와 각 정점의 수급을 확인했습니다. [여섯 단원의 학습 경로](#조건을-바꿔-다시-풀기)
- 격자·순위 복원·상위권 응용 8개 단원을 보강해 총 165개 단원과 백준 연습 추천 651건(서로 다른 문제 546개)을 수록했습니다. 새 단원에서 다루는 28문제의 번호·제목을 백준 원문과 대조하고, 대표 구현 8개는 공식 예제 입력 18개를 표준 입력으로 전달해 예상 출력과 대조했습니다. [새 단원의 학습 경로](#시뮬레이션에서-상위권-문제까지)
- 모델링과 자료구조 응용을 보강한 시점에는 총 157개 단원, 백준 추천 623건(서로 다른 문제 522개)이 되었습니다. 새 단원의 연습문제 27개는 번호와 제목을 백준 원문과 대조했습니다. 각 단원의 대표 구현을 표준 입출력으로 실행해 공식 예제 20개를 검산했습니다. 구성 문제는 출력 조건, 실수 문제는 원문이 허용하는 오차로 판정했습니다. [응용 단원 학습 순서](#문제-모델링과-자료구조-응용)
- 이번 확장 직전의 1판에는 149개 단원과 백준 추천 596건(서로 다른 문제 497개)을 수록했습니다. 새 8개 단원의 참고 구현으로 백준 공식 예제 13개를 로컬에서 실행해 출력을 대조했습니다. [단원별 학습 목표](#1판-학습-목표)
- 141개 개념의 상태 표현·정당성·추가 계산 예제를 보강하고 알고리즘 읽기 가이드를 추가했습니다.
- 백준 서비스 재개 후 141개 개념의 연습문제를 백준 원문으로 교체했습니다. 2026년 11월 28일 기준 추천 570건에 쓰인 고유 문제 477개의 번호와 제목을 공식 문제 페이지와 대조했습니다. 한 문제를 여러 단원에서 다루는 경우에는 각 단원에서 연습할 연산을 적었습니다. [백준 재오픈 공지](https://acmicpc.net/board/view/166446)
- 이전 판에서 선형 점화식의 k번째 항과 곱셈적 함수 합의 문제 식별자를 정정했습니다.
- 최소 비용 유량의 문서 예제에서 경로 비용 초기화와 반환을 보완하고 실행 검사를 추가했습니다.
- 다항식 테일러 이동의 `n == mod` 경계, 적분 분모의 가역 조건, 작은 소수에서의 뉴턴 정밀도, mod 2 제곱근·카탈란 수 처리를 수정하고 회귀 테스트를 추가했습니다.
- Python 3.12와 테스트 의존성 버전을 명시하고, 필수 설명·테스트 함수·문제 목록·문서 앵커를 검사하도록 검증 도구를 보강했습니다.

문서의 Python 코드 블록은 모두 구문 검사하고, 완료한 각 단원에는 자동 실행할 예제를 적어도 하나 둡니다. 실행 표시가 있는 블록은 별도 프로세스에서 기대값까지 확인합니다. 외부 URL 접속은 네트워크·로그인·요청 제한의 영향을 받으므로 기본 CI와 분리해 결과를 확인합니다.
