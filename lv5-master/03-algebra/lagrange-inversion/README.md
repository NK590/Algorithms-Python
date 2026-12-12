---
level: 5
order: 10
tags: [lagrange-inversion, algebra]
prerequisites: [polynomial-composition, modular-inverse]
time: O(n² log n)
space: O(n)
status: done
---

# 라그랑주 역전과 합성 역함수

## 1. 언제 쓰나

Y=xΦ(Y)를 만족하는 급수에서 n차 계수 하나를 구합니다.

선수 단원 · [다항식 합성과 블록 분할](../polynomial-composition/) · [Modular Inverse (모듈러 역원)](../../../lv2-intermediate/06-number-theory/modular-inverse/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

Φ의 상수항은 0이 아니며 법 p는 n보다 큰 소수입니다. 라그랑주 역전 공식은 [xⁿ]Y=[tⁿ⁻¹]Φ(t)ⁿ/n입니다. 따라서 n항까지만 남겨 거듭제곱합니다.

### 왜 이 방법이 맞는가

형식적 유수는 −1차 계수입니다. n[xⁿ]Y는 Y′(x)/xⁿ의 유수이고 t=Y(x)를 대입하면 Φ(t)ⁿ/tⁿ의 유수입니다. 치환은 단항식 tᵏdt에서 k≠−1이면 미분의 유수가 0이고 k=−1이면 Y′/Y의 유수가 1이라 성립합니다. 정수 계수에서 이 항등식을 얻고 나서 법 p로 줄입니다.

### 작은 예제로 검산하기

함수의 입력은 `phi,n,p` 순서로 읽습니다. `solve([1, 0, 1], 5, 101)`에서 기대할 반환값은 `2`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

Φ=1+t²이고 n=5이면 (1+t²)⁵의 4차 항은 10입니다. 5로 나누면 2입니다. 실제 전개 Y=x+x³+2x⁵+…와 일치합니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(phi,n,p)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[[1,0,1],5,101]` → 출력 `2`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv5-master/03-algebra/lagrange-inversion/solution.py")
assert s.solve([1, 0, 1], 5, 101) == 2
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(n² log n), 공간은 O(n)입니다. 절단 곱은 이차 시간입니다. 한 항만 필요할 때와 전 계수가 필요할 때를 비교합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · p=n이어도 역원을 구하면 될까요?</summary>

n이 0과 합동이므로 나눌 수 없습니다. 정수에서 나눈 후 줄이거나 직접 점화식을 씁니다.

</details>

## 7. 변형과 응용

합성 역함수 F(Y)=x에서는 Φ(t)=t/F(t)로 바꿉니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. Φ=1+t일 때 모든 양의 차수 계수가 1인지 확인하세요.
