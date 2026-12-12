---
level: 4
order: 11
tags: [pohlig-hellman, number-theory]
prerequisites: [primitive-root, discrete-logarithm, chinese-remainder-theorem]
time: 시행 나눗셈 O(√p), 이후 O(Σ(q+e log p)) 모듈러 곱
space: O(max q+log p)
status: done
---

# 폴리그–헬먼 이산 로그

## 1. 언제 쓰나

소수 p에서 원시근 g의 지수를 구할 때 p−1의 소인수가 작습니다.

선수 단원 · [원시근과 단위근](../primitive-root/) · [이산 로그 (Baby-step Giant-step)](../discrete-logarithm/) · [Chinese Remainder Theorem (중국인의 나머지 정리)](../../../lv3-advanced/02-number-theory/chinese-remainder-theorem/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

각 소수 거듭제곱 qᵉ에 대해 x의 낮은 자리부터 구합니다. 이미 알아낸 부분 r을 제거해 (h/gʳ)^((p−1)/q^(j+1))을 만들고 밑 g^((p−1)/q)의 작은 로그 표에서 다음 자리를 찾습니다.

### 왜 이 방법이 맞는가

x−r이 qʲ의 배수이므로 승산 후에는 q진 j번째 자리만 남습니다. 더 높은 자리는 p−1의 배수가 되어 사라집니다. 서로소인 qᵉ별 나머지는 중국인의 나머지 정리로 유일하게 결합됩니다.

### 작은 예제로 검산하기

함수의 입력은 `g, h, p` 순서로 읽습니다. `solve(2, 6, 13)`에서 기대할 반환값은 `5`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

p=13에서 2⁵=6입니다. 12=4×3이므로 4에 대한 지수는 1, 3에 대한 지수는 2입니다. 1+4t가 3으로 나눈 나머지 2가 되려면 t=1입니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(g, h, p)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[2,6,13]` → 출력 `5`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/01-number-theory/pohlig-hellman/solution.py")
assert s.solve(2, 6, 13) == 5
```

## 5. 복잡도와 입력 크기 가이드

시간은 시행 나눗셈 O(√p), 이후 O(Σ(q+e log p)) 모듈러 곱, 공간은 O(max q+log p)입니다. q는 각 소인수이고 e는 지수입니다. 큰 q의 표는 BSGS로 대체할 수 있습니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 밑이 원시근이 아니면?</summary>

법 7에서 2의 위수는 3입니다. 이 구현은 원시근을 요구하며 그렇지 않으면 예외를 냅니다.

</details>

## 7. 변형과 응용

원시근이 아닌 경우 먼저 실제 위수를 구해 인수분해합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 소수 법에서 0이 목표일 때 해가 없는 이유를 쓰세요.
