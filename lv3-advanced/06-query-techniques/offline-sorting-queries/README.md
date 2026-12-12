---
level: 3
order: 4
tags: [offline, fenwick-tree, sweep]
prerequisites: [fenwick-tree, sweeping]
time: O(N log N + Q log Q + Q log N)
space: O(N+Q)
status: done
---

# 오프라인 정렬 쿼리와 펜윅 트리

## 1. 언제 쓰나 (문제 신호)

값이 바뀌지 않는 수열에서 구간마다 서로 다른 기준 k를 초과하는 원소 수를 구합니다. 모든 질의를 미리 읽고 순서를 바꿀 수 있어야 합니다.

먼저 읽기 · [Fenwick Tree](../../01-range-query-structures/fenwick-tree/) · [Sweep Line](../../../lv2-intermediate/08-search-techniques/sweeping/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

값을 큰 순서로 정렬하되 원래 위치를 기억합니다. 질의도 k 내림차순으로 정렬합니다. 아직 처리하지 않은 값 중 k보다 큰 모든 값의 **원래 위치**에 1을 더합니다. 펜윅 트리는 현재 켜진 위치의 구간 합을 줍니다.

### 왜 이 방법이 맞는가

처음에 모든 위치는 꺼져 있습니다. 기준이 내려갈수록 이전에 켠 위치는 계속 조건을 만족합니다. 이번에 멈춘 원소부터는 모두 k 이하입니다. 따라서 트리의 각 위치는 조건의 지시값과 정확히 일치합니다.

### 작은 예제로 검산하기

`[5, 2, 5, 1]` 전체에서 5 초과는 0개, 2 초과는 2개입니다. k가 값과 같을 때 켜는 시점이 달라지면 두 답 모두 틀립니다.

## 3. 손으로 따라가기

입력 순서로 A = [1,4)에서 1 초과, B = [0,3)에서 5 초과, C = [0,4)에서 2 초과를 묻습니다.

| 처리 | 이번에 켠 위치 | 위치별 상태 | 답 |
|---|---|---|---|
| B | 없음 | 0000 | 0 |
| C | 0, 2 | 1010 | 2 |
| A | 1 | 1110 | 2 |

출력은 원래 번호로 되돌려 A, B, C 순의 2, 0, 2입니다.

## 4. 구현

저장소 루트에서 `python tools/export_solution.py offline-sorting-queries > submit.py`를 실행하면 필요한 정의까지 한 파일로 묶입니다. 문제별 입출력은 아래 형식을 확인하세요.

인덱스는 0부터, 오른쪽 끝은 제외합니다. 직접 실행은 백준 13537 형식입니다. 단일 파일 제출 시 맨 위의 파일 로딩을 [FenwickTree 정의](../../01-range-query-structures/fenwick-tree/solution.py)로 교체하세요.

[참고 구현](solution.py) · [비교 테스트](test_solution.py)

저장소 최상위 폴더에서 실행하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv3-advanced/06-query-techniques/offline-sorting-queries/solution.py")
q = [(1, 4, 1), (0, 3, 5), (0, 4, 2)]
assert s.count_greater([5, 2, 5, 1], q) == [2, 0, 2]
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(N log N + Q log Q + Q log N), 공간은 O(N+Q)입니다. 각 위치가 한 번씩만 갱신됩니다. 질의를 저장할 공간과 정렬 비용도 포함해야 합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 수열 [4]에서 4 초과 개수를 묻는 질의와 값 4의 활성화 중 어느 것이 먼저일까?</summary>

먼저 활성화하면 1로 잘못 셉니다. 질의부터 답하고 같은 값은 더 낮은 기준에서 활성화합니다.

</details>

두 사건을 한 배열로 정렬한다면 같은 값에서 초과 질의를 먼저 처리해야 합니다. 이상 질의라면 순서를 뒤집습니다. 직전 답으로 질의를 해독해야 한다면 오프라인 처리가 성립하지 않습니다.

## 7. 변형과 응용

왼쪽에서 오른쪽으로 쓸면서 값마다 마지막 등장 위치에만 1을 두면 구간의 서로 다른 값 개수도 얻습니다.

## 8. 연습문제

[백준 세 문제와 단계별 힌트](problems.md)

## 9. 다음 단계

같은 수열을 [머지 소트 트리](../../../lv4-expert/03-advanced-data-structures/merge-sort-tree/)로 처리하고 질의 순서를 유지하는 비용을 비교하세요.
