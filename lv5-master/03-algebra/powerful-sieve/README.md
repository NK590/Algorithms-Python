---
level: 5
order: 8
tags: [powerful-sieve, algebra]
prerequisites: [min-25-sieve, dirichlet-hyperbola]
time: 체 O(√N log log N)와 방문 후보 비용
space: O(√N)
status: done
---

# 파워풀 수 체

## 1. 언제 쓰나

곱셈적 함수의 합을 제곱 인수가 많은 작은 후보들로 줄입니다.

선수 단원 · [민-25 체 (Min_25 Sieve)](../min-25-sieve/) · [디리클레 쌍곡선 방법](../../../lv4-expert/01-number-theory/dirichlet-hyperbola/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

예제로 rad(n), 즉 서로 다른 소인수의 곱을 합산합니다. g(n)=n과 디리클레 합성곱 rad=g*h를 구성합니다. h(p)=0이며 e≥2에서 h(pᵉ)=p−p²입니다.

### 왜 이 방법이 맞는가

소수 거듭제곱에서 h(pᵉ)=rad(pᵉ)−p·rad(pᵉ⁻¹)로 두면 전개 시 중간 항이 소거됩니다. 따라서 h가 0이 아닌 수는 모든 소인수의 지수가 2 이상입니다. 각 d마다 h(d)와 1부터 ⌊N/d⌋까지의 합을 곱합니다.

### 작은 예제로 검산하기

함수의 입력은 `n` 순서로 읽습니다. `solve(5)`에서 기대할 반환값은 `13`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

N=5에서 d=1은 15를 기여하고 d=4는 h(4)=−2를 기여합니다. 합은 13으로 1+2+3+2+5와 일치합니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(n)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[5]` → 출력 `13`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv5-master/03-algebra/powerful-sieve/solution.py")
assert s.solve(5) == 13
```

## 5. 복잡도와 입력 크기 가이드

시간은 체 O(√N log log N)와 방문 후보 비용, 공간은 O(√N)입니다. 후보는 a²b³ 꼴로 표현되어 O(√N)개입니다. 소수별 반복은 범위를 넘으면 즉시 중단합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 제곱수만 열거하면 될까요?</summary>

8도 지수가 3인 파워풀 수입니다. p²에서 시작해 p를 한 번씩 더 곱합니다.

</details>

## 7. 변형과 응용

기준 g는 소수에서 목표와 같고 누적합을 빨리 계산할 수 있어야 합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. h(1)과 h(36)을 구해 검산하세요.
