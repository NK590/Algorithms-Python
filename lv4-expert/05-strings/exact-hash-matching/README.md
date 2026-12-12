---
level: 4
order: 18
tags: [exact-hash-matching, strings]
prerequisites: [rabin-karp, kmp]
time: O(n+m+cm) 최악, KMP 대안 O(n+m)
space: 결과 외 O(1) 정수
status: done
---

# 해시 충돌과 결정적 문자열 검증

## 1. 언제 쓰나

빠른 문자열 해시 후보를 얻은 뒤 충돌에도 정확한 위치를 보장합니다.

선수 단원 · [Rabin-Karp Algorithm (라빈-카프 알고리즘)](../../../lv2-intermediate/07-strings/rabin-karp/) · [KMP Algorithm (KMP 알고리즘)](../../../lv2-intermediate/07-strings/kmp/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

문자 코드 다항식의 밑을 257로 두고 길이 m 창의 맨 앞 항을 제거한 뒤 한 칸 이동합니다. 해시가 같을 때만 원문을 startswith로 비교합니다.

### 왜 이 방법이 맞는가

같은 문자열은 모든 항이 같아 동일 해시를 가집니다. 따라서 해시가 다른 창은 안전하게 제외됩니다. 같은 창은 원문 전부를 다시 검사하므로 법이 작아 충돌이 일어나도 틀린 위치는 남지 않습니다.

### 작은 예제로 검산하기

함수의 입력은 `text, pattern, mod` 순서로 읽습니다. `solve('aca', 'a', 2)`에서 기대할 반환값은 `[0, 2]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

법 2에서 a와 c의 문자 코드는 97,99로 모두 홀수입니다. aca에서 a를 검색하면 세 창이 전부 후보지만 1번은 원문 비교로 제거됩니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(text, pattern, mod)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `["aca","a",2]` → 출력 `[0,2]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/05-strings/exact-hash-matching/solution.py")
assert s.solve('aca', 'a', 2) == [0, 2]
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(n+m+cm) 최악, KMP 대안 O(n+m), 공간은 결과 외 O(1) 정수입니다. c는 후보 수입니다. 반복 문자가 많은 경우 실제 일치가 많아 재검사 비용도 커집니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 서로 다른 두 법을 쓰면 충돌 가능성이 0일까요?</summary>

유한한 해시 쌍보다 문자열이 많으면 충돌이 있습니다. 최악 시간까지 보장하려면 KMP로 전환합니다.

</details>

## 7. 변형과 응용

동일 길이 패턴 여러 개는 해시마다 원문 목록을 보관합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 길이 0 패턴은 모든 경계를 반환하도록 테스트하세요.
