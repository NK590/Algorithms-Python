---
level: 1
order: 3
tags: [data-structure, deque]
prerequisites: [queue, stack]
time: 양끝 push·pop O(1)
space: O(n)
status: done
---

# Deque (덱, Double-ended Queue)

> **한 줄 요약**: 양쪽 끝에서 넣고 뺄 수 있는 자료구조. 스택과 큐를 모두 흉내 낼 수 있다.

## 1. 언제 쓰나 (문제 신호)

- **앞과 뒤 양쪽**에서 원소를 넣고 빼야 할 때: 회문 검사, 회전하는 큐, 양방향 처리
- **슬라이딩 윈도우 최솟값/최댓값**처럼 오래된 쪽은 앞에서 빼고 새 쪽은 뒤에서 관리하는 문제 → [슬라이딩 윈도우](../../../lv2-intermediate/08-search-techniques/sliding-window/)
- **0-1 BFS**: 비용 0 간선은 앞에, 비용 1 간선은 뒤에 넣는다 → [0-1 BFS](../../../lv2-intermediate/01-shortest-path/zero-one-bfs/)

## 2. 핵심 아이디어

- 스택이 한쪽 끝에서만, 큐가 한쪽에서 넣고 반대쪽에서 빼는 것이라면, 덱은 **네 가지(앞/뒤 × 넣기/빼기) 모두 O(1)** 입니다.
- 한쪽 끝에서만 쓰면 스택, 뒤에 넣고 앞에서 빼면 큐입니다.
- 파이썬에서는 `collections.deque`가 이것입니다. (`append`, `appendleft`, `pop`, `popleft`)
- 직접 만들 때는 **원형 배열**을 씁니다. 머리(head) 위치와 크기를 기억하고, 앞에 넣을 때는 머리를 한 칸 **뒤로**(`head − 1`, 0 아래로 내려가면 배열 끝으로) 옮깁니다. 배열이 가득 차면 두 배로 키우면서 머리를 0번으로 되돌려 일렬로 펴 줍니다.

**주의**: `deque`는 양끝 접근만 O(1)이고, **가운데 인덱스 접근(`d[i]`)은 O(n)** 입니다.

### 무엇을 저장하고 어떻게 움직이나

덱은 앞과 뒤의 삽입·삭제를 모두 지원하지만 임의 위치의 빠른 접근을 위한 구조는 아닙니다. 현재 문제에서 원소가 어느 쪽으로 들어오고 어느 쪽으로 나가는지 네 연산을 분리해서 적어 보세요.

### 왜 이 방법이 맞는가

한쪽에 넣고 반대쪽에서 꺼내면 FIFO, 같은 쪽에서 꺼내면 LIFO입니다. 0-1 BFS에서는 비용 0으로 이동한 후보를 앞에, 비용 1인 후보를 뒤에 넣어 처리 우선순위를 유지합니다. 연산의 방향 자체가 알고리즘의 순서를 표현합니다.

### 작은 예제로 검산하기

덱 `[2,3]`에 앞쪽으로 1, 뒤쪽으로 4를 넣으면 `[1,2,3,4]`입니다. 한 칸 회전은 앞 원소를 뒤로 옮기는 것과 같지만, k가 크면 먼저 길이로 나눈 나머지로 줄여 불필요한 이동을 피합니다.

## 3. 손으로 따라가기

용량 2의 덱에서 `push_back 2`, `push_front 1`, `push_back 3`:

| 연산 | 배열 (`_`는 빈 칸) | head | size | 설명 |
|---|---|---|---|---|
| `push_back 2` | `[2, _]` | 0 | 1 | 머리 + 크기 위치에 저장 |
| `push_front 1` | `[2, 1]` | 1 | 2 | 머리를 `(0 − 1) % 2 = 1`로. 앞쪽으로 돌아 배열 끝에 저장 |
| `push_back 3` | `[1, 2, 3, _]` | 0 | 3 | 가득 차서 두 배로 키움. 머리부터 순서대로 펴서 `[1, 2]`를 옮김 |

논리적인 순서는 항상 `1, 2, 3`입니다.

**회문 판별** `abcba`: 양 끝에서 하나씩 꺼내 비교합니다. `a/a` 같음 → `b/b` 같음 → 남은 `c` 하나 → 회문.

## 4. 구현

전체 코드는 [solution.py](solution.py)에 있습니다.

```python
def push_front(self, value):
    if self._size == len(self._data):
        self._grow()
    self._head = (self._head - 1) % len(self._data)   # 한 칸 앞으로, 0 아래면 끝으로 돌아간다
    self._data[self._head] = value
    self._size += 1
```

`push_back`, `pop_front`, `pop_back`, `front`, `back`, `to_list`, 회문 검사(`is_palindrome`), 명령 처리(`process_commands`)도 있습니다. 직접 실행하면 `N`과 N개의 명령을 받아 결과를 출력합니다. (비었을 때 -1)

### 직접 실행해 보기

저장소 최상위 폴더에서 실행하세요. `assert`가 통과하면 아무것도 출력되지 않습니다.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv1-elementary/01-data-structures/deque/solution.py")
q = s.Deque()
q.push_back(3)
q.push_front(1)
assert q.pop_back() == 3 and q.pop_front() == 1
```

## 5. 복잡도와 입력 크기 가이드

- 양쪽 끝의 넣기·빼기는 모두 O(1)입니다. 배열이 커지는 순간만 O(n)이지만 평균(분할 상환)으로는 O(1)입니다.
- 가운데 접근 `d[i]`는 O(n)이니 인덱스로 자주 접근해야 한다면 리스트가 맞습니다. ([복잡도 치트시트](../../../docs/complexity-cheatsheet.md))

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 빈 덱에 뒤로 1을 넣고 앞으로 2를 넣은 뒤 뒤에서 꺼내면 2일까?</summary>

순서는 [2, 1]입니다. 마지막으로 삽입한 쪽과 제거하는 쪽이 다르므로 뒤에서는 1이 나옵니다.

</details>

- **리스트로 덱 만들기**: `list.pop(0)`, `insert(0, x)`는 O(n). `deque`를 쓰세요.
- **가운데 인덱스 접근**: `deque[i]`가 O(n)이라 반복문 안에서 쓰면 느려집니다.
- **빈 덱에서 꺼내기**: `IndexError`. 문제에서 "비어 있으면 -1"처럼 규칙이 있는지 확인하세요.
- **원형 배열의 인덱스 계산**: 앞에 넣을 때 `head - 1`이 음수가 되면 `% 길이`로 돌려 줘야 합니다. 파이썬의 `%`는 음수에도 0 이상을 주니 편하지만 다른 언어에서는 `+ 길이`를 더해야 합니다.
- **덱의 `rotate`**: `deque.rotate(k)`는 O(k)입니다. 크게 돌릴 때는 `k % len`을 먼저 계산하세요.

## 7. 변형과 응용

- **슬라이딩 윈도우 최솟값**: 윈도우 안에서 후보가 될 수 있는 값만 덱에 단조롭게 유지 → [슬라이딩 윈도우](../../../lv2-intermediate/08-search-techniques/sliding-window/)
- **0-1 BFS**: [0-1 BFS](../../../lv2-intermediate/01-shortest-path/zero-one-bfs/)
- **뒤집기 플래그**: "배열을 R로 뒤집고 D로 앞을 지운다" 같은 문제는 실제로 뒤집지 않고 방향 플래그만 바꾸며 덱의 양쪽에서 지웁니다.

## 8. 연습문제

[problems.md](problems.md)에 쉬운 것부터 어려운 순서로 정리했습니다.

## 9. 다음 단계

- 선행: [큐](../queue/), [스택](../stack/)
- 이어서: [0-1 BFS](../../../lv2-intermediate/01-shortest-path/zero-one-bfs/), [슬라이딩 윈도우](../../../lv2-intermediate/08-search-techniques/sliding-window/)
