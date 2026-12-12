---
level: 4
order: 7
tags: [number-theory, bsgs, meet-in-the-middle]
prerequisites: [meet-in-the-middle, modular-inverse]
time: 기대 O(√m) 모듈러 연산
space: O(√m)
status: done
---

# 이산 로그 (Baby-step Giant-step)

## 1. 언제 쓰나 (문제 신호)

거듭제곱의 결과 b를 알고 `a^x ≡ b (mod m)`인 가장 작은 음이 아닌 지수 x를 찾습니다. 여기서는 법이 2 이상이고 밑이 법과 서로소인 경우를 다룹니다.

먼저 읽기 · [중간에서 만나기](../../../lv3-advanced/06-query-techniques/meet-in-the-middle/) · [Modular Inverse](../../../lv2-intermediate/06-number-theory/modular-inverse/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

`L = ⌈√m⌉`으로 놓고 x를 iL+j로 분해합니다. 작은 걸음에서는 `a^j`와 그 값을 처음 만드는 j를 표에 넣습니다. 큰 걸음에서는 b에 `(a^L)⁻¹`을 반복해서 곱하며 표에서 찾습니다.

### 왜 이 방법이 맞는가

서로소이면 a의 위수는 φ(m) 이하이므로 해가 있다면 m보다 작은 해가 있습니다. i,j를 각각 0부터 L−1까지 잡으면 이 범위가 모두 포함됩니다. 충돌 조건 `a^j = b·a^(−iL)`의 양변에 `a^(iL)`을 곱하면 원식이 됩니다. 작은 i부터, 같은 값에서는 가장 작은 j부터 선택하므로 최소 지수입니다.

### 작은 예제로 검산하기

법 13에서 `2^x ≡ 6`을 풉니다. L=4이고 작은 걸음은 1, 2, 4, 8입니다. 2⁴ ≡ 3의 역원은 9이므로 6×9 ≡ 2에서 j=1을 찾습니다. x=5입니다.

## 3. 손으로 따라가기

| i | 비교할 값 | 일치한 j | 후보 |
|---|---|---|---|
| 0 | 6 | 없음 | 0~3에 해 없음 |
| 1 | 2 | 1 | 4+1=5 |

이제 법 7, 밑 2로 바꿉니다. 거듭제곱은 1,2,4를 반복합니다. 목표가 3이면 큰 걸음의 어떤 값도 작은 걸음 표에 없습니다.

## 4. 구현

`discrete_log(a,b,m)`는 해가 없을 때 None을 반환합니다. 0의 0제곱은 1로 약속하고 밑 0을 별도 처리합니다. 직접 실행은 입력이 끝날 때까지 p a b를 읽고 최소 지수 또는 `no solution`을 출력합니다.

[참고 구현](solution.py) · [비교 테스트](test_solution.py)

저장소 최상위 폴더에서 실행하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/01-number-theory/discrete-logarithm/solution.py")
assert s.discrete_log(2, 6, 13) == 5
assert s.discrete_log(2, 3, 7) is None
assert s.discrete_log(1, 1, 17) == 0
```

## 5. 복잡도와 입력 크기 가이드

시간은 기대 O(√m) 모듈러 연산, 공간은 O(√m)입니다. 해시 조회 평균 비용을 상수로 보았습니다. m이 10¹⁸이면 작은 걸음만 약 10억 개입니다. 밑의 위수가 알려졌다면 그 값을 탐색 상한으로 줄이세요.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 법 7에서 밑 1의 작은 걸음 표에 지수를 덮어쓰면 목표 1의 최소 지수를 찾을 수 있을까?</summary>

모든 거듭제곱이 1이라 지수 0이 지워집니다. 각 나머지의 첫 지수만 저장합니다.

</details>

`baby[value] = j`로 덮어쓰면 밑 1에서 지수 0을 놓칩니다. `setdefault`로 최초의 지수를 남기세요. 서로소가 아닌 일반적인 입력에는 역원이 없으므로 먼저 공약수 처리가 필요합니다.

## 7. 변형과 응용

여러 질의가 같은 밑과 법을 사용하면 작은 걸음 표와 역원을 한 번만 구합니다. 위수를 소인수별로 쪼개 푸는 방법도 있습니다.

## 8. 연습문제

[백준 세 문제와 단계별 힌트](problems.md)

## 9. 다음 단계

[원시근](../primitive-root/)을 밑으로 택하면 어느 나머지에 해가 존재하는지 증명하세요.
