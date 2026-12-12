# 기업 코딩 테스트 · 8주

[모든 경로](README.md) · 주당 8시간 기준 · 선수 경험은 기본 구현, 완전 탐색과 BFS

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

## 5~8주 · 시간 제한이 있는 구현

- [ ] **5주차** · 값의 존재 여부와 최솟값 질문을 나눈다.
  - [Hash Table (해시 테이블)](../../lv1-elementary/01-data-structures/hash-table/) → [14425 문자열 집합](https://acmicpc.net/problem/14425)
  - [Priority Queue (우선순위 큐)와 힙](../../lv1-elementary/01-data-structures/priority-queue/) → [2075 N번째 큰 수](https://acmicpc.net/problem/2075)
  - 복습 · 1주차 25192번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **6주차** · 한 번 방문한 칸을 다시 쓸 수 있는 조건을 말한다.
  - [Connected Components (연결 요소)](../../lv1-elementary/05-graph-basics/connected-components/) → [11724 연결 요소의 개수](https://acmicpc.net/problem/11724)
  - [여러 시작점의 BFS와 위험 확산 (Multi-source BFS)](../../lv1-elementary/05-graph-basics/multi-source-bfs/) → [4179 불!](https://acmicpc.net/problem/4179)
  - 복습 · 2주차 2164번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **7주차** · 창에서 빠지는 항목과 더 이상 답이 될 수 없는 후보를 구분한다.
  - [Sliding Window (슬라이딩 윈도우)](../../lv2-intermediate/08-search-techniques/sliding-window/) → [21921 블로그](https://acmicpc.net/problem/21921)
  - [Monotonic Stack (모노톤 스택)](../../lv2-intermediate/08-search-techniques/monotonic-stack/) → [2493 탑](https://acmicpc.net/problem/2493)
  - 복습 · 3주차 2470번의 풀이와 복잡도를 기억으로 다시 씁니다.
- [ ] **8주차** · 동시에 이동하는 물체를 순서대로 갱신한 오답을 만든다.
  - [Implementation and Simulation (구현·시뮬레이션)](../../lv0-basics/05-implementation/simulation/) → [14499 주사위 굴리기](https://acmicpc.net/problem/14499)
  - [격자의 동시 갱신 (Synchronous Grid Update)](../../lv1-elementary/05-graph-basics/synchronous-grid/) → [17144 미세먼지 안녕!](https://acmicpc.net/problem/17144)
  - 복습 · 4주차 1654번의 풀이와 복잡도를 기억으로 다시 씁니다.

**통과 기준** · 90분 안에 두 문제를 풀고 제출 전 경계 입력 세 개를 직접 만든다. 네 주 동안 틀린 문제 중 두 개를 골라 해설 없이 다시 풉니다. 막히면 해당 주차의 두 번째 단원 예제부터 복습합니다.

## 최종 점검

- [ ] [실전 모의 대회 제2회](../mock-contests.md#제2회)를 제한 시간 안에 치르고, 이미 푼 세트라면 [기출 종합 평가](../contest-review.md)를 사용합니다.
- [ ] 실패 유형을 모델링, 증명, 구현, 시간 관리로 나누어 적습니다.
- [ ] 일주일 뒤 미해결 문제를 다시 풀거나, 전부 풀었다면 가장 오래 걸린 문제의 다른 풀이를 검산합니다.
