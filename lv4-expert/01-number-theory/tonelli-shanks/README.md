---
level: 4
order: 10
tags: [tonelli-shanks, number-theory]
prerequisites: [fermat-little-theorem, primitive-root]
time: O((z+log p) log p) 모듈러 곱
space: O(1)
status: done
---

# 톤넬리–섕크스

## 1. 언제 쓰나

소수 p에서 x²≡a의 해가 존재하는지와 실제 해를 구합니다.

선수 단원 · [Fermat's Little Theorem (페르마의 소정리)](../../../lv2-intermediate/06-number-theory/fermat-little-theorem/) · [원시근과 단위근](../primitive-root/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

홀수 소수에서 p−1을 홀수 q와 2ˢ의 곱으로 나눕니다. 비제곱잉여 z를 찾아 c=z^q로 둡니다. r=a^((q+1)/2), t=a^q이면 r²=a·t입니다.

### 왜 이 방법이 맞는가

c의 위수는 2ˢ이고 제곱잉여의 t는 그보다 작은 2의 거듭제곱 위수를 가집니다. t의 위수가 2ⁱ이면 b=c^(2^(s−i−1))의 제곱도 위수 2ⁱ입니다. t와 b²의 2^(i−1)제곱이 모두 −1이므로 곱의 위수는 감소합니다. r에 b를 곱해 불변식을 유지합니다.

### 작은 예제로 검산하기

함수의 입력은 `a, p` 순서로 읽습니다. `solve(10, 13)`에서 기대할 반환값은 `6`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

법 13에서 10은 제곱잉여입니다. q=3, s=2, z=2이면 c=8, r=9, t=12입니다. b=8로 갱신하면 r=7, t=1입니다. 두 근 7과 6 중 작은 6을 반환합니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(a, p)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[10,13]` → 출력 `6`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/01-number-theory/tonelli-shanks/solution.py")
assert s.solve(10, 13) == 6
```

## 5. 복잡도와 입력 크기 가이드

시간은 O((z+log p) log p) 모듈러 곱, 공간은 O(1)입니다. z는 처음 찾은 비제곱잉여입니다. 입력의 소수 조건은 호출자가 확인합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · a=0에도 오일러 판정을 바로 적용할까요?</summary>

0은 제곱근 0을 가지지만 판정식의 값이 1이 아닙니다. p=2와 함께 먼저 처리합니다.

</details>

## 7. 변형과 응용

해가 없으면 null입니다. 합성수는 소수 거듭제곱별 처리와 CRT가 필요합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 가능한 모든 소수 p에 대해 1의 두 근을 확인하세요.
