---
level: 4
order: 9
tags: [dirichlet-hyperbola, number-theory]
prerequisites: [divisor-sieve]
time: O(√N)
space: O(1)
status: done
---

# 디리클레 쌍곡선 방법

## 1. 언제 쓰나

1부터 N까지의 약수 개수와 약수 합을 모두 더하되 체를 만들기 어렵습니다.

선수 단원 · [Divisor Sieve (약수 체)](../../../lv1-elementary/06-number-theory/divisor-sieve/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

양의 격자점 ab≤N을 봅니다. a를 정하면 가능한 b는 ⌊N/a⌋개입니다. 같은 몫 q가 이어지는 가장 오른쪽 위치는 ⌊N/q⌋입니다.

### 왜 이 방법이 맞는가

각 점은 곱 ab의 약수 a 한 개에 대응합니다. 몫은 √N 왼쪽에서 입력 자체가 √N개 이하이고 오른쪽에서는 몫이 √N 이하입니다. 따라서 서로 다른 몫 구간은 최대 2√N개입니다.

### 작은 예제로 검산하기

함수의 입력은 `n` 순서로 읽습니다. `solve(5)`에서 기대할 반환값은 `[10, 21]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

N=5의 몫은 5,2,1,1,1입니다. 개수 합은 5+2+3=10입니다. 약수 합은 각 a에 몫을 곱해 5+4+3+4+5=21입니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(n)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[5]` → 출력 `[10,21]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/01-number-theory/dirichlet-hyperbola/solution.py")
assert s.solve(5) == [10, 21]
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(√N), 공간은 O(1)입니다. 정수 나눗셈 횟수 기준이며 N은 0 이상입니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 구간 끝을 N/(q+1)로 두면?</summary>

N=5, q=1에서 끝은 5입니다. N/(q+1)의 내림은 오히려 왼쪽 경계 바로 전입니다.

</details>

## 7. 변형과 응용

다른 가중치도 구간 합 공식이 있으면 적용할 수 있습니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 제곱 약수의 합을 구해 보세요.
