---
level: 4
order: 17
tags: [string, cyclic-shift, two-pointers]
prerequisites: [string-basics, kmp]
time: O(n)
space: O(n)
status: done
---

# 순환 문자열의 최소 표현

## 1. 언제 쓰나 (문제 신호)

원형으로 쓴 문자열의 시작점을 바꿔도 같은 대상으로 보고 싶을 때 사전순 최소 회전을 대표값으로 삼습니다. 같은 최솟값이 여러 번 나오면 가장 이른 위치를 고릅니다.

먼저 읽기 · [String Basics](../../../lv0-basics/01-data-structures/string-basics/) · [KMP Algorithm](../../../lv2-intermediate/07-strings/kmp/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

두 후보 i,j의 회전을 `text + text`에서 비교합니다. 앞 k글자가 같고 i 쪽의 다음 글자가 더 크면 i에서 i+k까지 한꺼번에 탈락시킵니다. 반대도 대칭입니다. 두 위치가 같아지면 하나를 한 칸 더 보냅니다.

### 왜 이 방법이 맞는가

0≤t≤k에 대해 i+t와 j+t에서 출발해도 k−t글자가 같고 같은 자리에서 승패가 납니다. 그러므로 패자 쪽에서 건너뛴 모든 위치에는 더 작은 회전이 존재합니다. n글자가 모두 같으면 두 시작점 차이가 주기입니다. 뒤쪽 후보는 이 주기만큼 앞선 동등한 후보가 있으므로 더 작은 인덱스를 택하면 됩니다.

### 작은 예제로 검산하기

`baba`의 회전은 baba, abab, baba, abab입니다. 최소 문자열은 abab이고 1과 3 중 0 기반 인덱스 1을 고릅니다.

## 3. 손으로 따라가기

`caba`에서 i=0, j=1로 시작합니다.

1. c > a이므로 0을 버립니다. 1은 j와 겹치므로 i=2입니다.
2. b > a이므로 i=3입니다.
3. a=a 다음에 c>b입니다. 3과 다음 위치를 건너뛰면 i가 범위를 벗어납니다. 남은 j=1이 가리키는 abac가 답입니다.

## 4. 구현

직접 실행은 한 줄을 받아 0 기반 시작 위치를 출력합니다. 빈 문자열의 위치는 0으로 약속합니다. `canonical`은 회전한 문자열을 돌려줍니다.

[참고 구현](solution.py) · [비교 테스트](test_solution.py)

저장소 최상위 폴더에서 실행하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/05-strings/minimum-rotation/solution.py")
assert s.minimum_rotation("baba") == 1
assert s.canonical("caba") == "abac"
assert s.canonical("acab") == "abac"
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(n), 공간은 O(n)입니다. 일치한 k글자의 비교 비용을 다음 k+1칸 이동에 청구합니다. 두 포인터가 이동한 총거리는 O(n)입니다. 인덱스에 나머지 연산을 쓰면 복제 문자열을 생략할 수 있습니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · "abab"와 "baba"는 각 위치의 글자가 다르니 회전으로도 다를까?</summary>

둘 다 최소 회전이 abab입니다. 정규화한 내용을 비교하고 시작 인덱스 0과 1은 비교하지 않습니다.

</details>

가장 작은 글자의 첫 위치만 고르면 `abaa`에서 0을 고르지만 실제 최소는 2에서 시작하는 aaab입니다. 회전 간 비교는 최대 n글자로 멈춰야 합니다.

## 7. 변형과 응용

뒤집어도 같은 목걸이라면 정방향과 역방향의 최소 회전을 각각 구해 더 작은 것을 씁니다. 동등한 시작점의 개수는 최소 주기에서 구합니다.

## 8. 연습문제

[백준 세 문제와 단계별 힌트](problems.md)

## 9. 다음 단계

[접미사 배열](../../../lv3-advanced/05-strings-advanced/suffix-array-lcp/)로 두 배 문자열을 정렬할 때 같은 회전의 인덱스가 뒤집히는 경우를 찾아보세요.
