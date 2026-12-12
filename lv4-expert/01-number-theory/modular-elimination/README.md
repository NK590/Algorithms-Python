---
level: 4
order: 13
tags: [modular-elimination, number-theory]
prerequisites: [gaussian-elimination, modular-inverse]
time: O(mn min(m,n)+n log p)
space: O(mn)
status: done
---

# 소수 법 가우스 소거

## 1. 언제 쓰나

연립합동식에서 해의 개수와 대표 해가 필요합니다.

선수 단원 · [가우스 소거와 랭크](../../../lv3-advanced/02-number-theory/gaussian-elimination/) · [Modular Inverse (모듈러 역원)](../../../lv2-intermediate/06-number-theory/modular-inverse/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

소수 p에서 마지막 열을 우변으로 둡니다. 각 피벗에 역원을 곱하고 다른 행에서 해당 열을 제거합니다. 피벗 열 번호와 자유 열을 구분합니다.

### 왜 이 방법이 맞는가

기본 행 연산은 소수체에서 역연산이 있습니다. 모순이 없다면 자유 열 n−r개를 독립적으로 고를 때 피벗 변수들이 하나씩 정해집니다. 따라서 해는 p^(n−r)개이고 대표 해는 자유 변수를 0으로 둔 것입니다.

### 작은 예제로 검산하기

함수의 입력은 `rows,p` 순서로 읽습니다. `solve([[2, 1, 4]], 5)`에서 기대할 반환값은 `[5, [2, 0]]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

법 5에서 2x+y=4는 2의 역원 3을 곱해 x+3y=2가 됩니다. y를 0으로 둔 대표 해는 [2,0]이고 해는 다섯 개입니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(rows,p)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[[[2,1,4]],5]` → 출력 `[5,[2,0]]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv4-expert/01-number-theory/modular-elimination/solution.py")
assert s.solve([[2, 1, 4]], 5) == [5, [2, 0]]
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(mn min(m,n)+n log p), 공간은 O(mn)입니다. m은 행 수, n은 변수 수입니다. 법 2에서는 비트셋으로 행 전체를 XOR할 수 있습니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 합성수 법에서도 피벗이 0이 아니면 충분할까요?</summary>

법 6의 2는 역원이 없습니다. 입력이 소수인지부터 확인합니다.

</details>

## 7. 변형과 응용

해 개수만 필요하면 전진 소거만으로 랭크를 얻습니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 모순을 만드는 두 식을 추가해 보세요.
