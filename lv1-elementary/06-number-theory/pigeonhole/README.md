---
level: 1
order: 6
tags: [pigeonhole, number-theory]
prerequisites: [modular-arithmetic, prefix-sum]
time: O(n)
space: O(n)
status: done
---

# 비둘기집 원리와 배수 구간

## 1. 언제 쓰나

수열에 합이 길이의 배수인 구간이 반드시 존재하는지 묻습니다.

선수 단원 · [Modular Arithmetic (나머지 연산)](../../../lv0-basics/02-number-theory/modular-arithmetic/) · [Prefix Sum (누적 합)](../../04-range-techniques/prefix-sum/)

## 2. 핵심 아이디어

### 무엇을 저장하고 어떻게 움직이나

길이 n의 수열에서 누적 합을 n으로 나눈 나머지를 기록합니다. 나머지별 최초 경계를 보관하고 같은 나머지가 나오면 두 경계를 반환합니다. 오른쪽 경계는 제외합니다.

### 왜 이 방법이 맞는가

빈 접두사까지 경계는 n+1개인데 상자는 나머지 0부터 n−1까지 n개입니다. 적어도 두 경계가 겹칩니다. 두 합의 차는 그 사이의 비어 있지 않은 구간 합이며 n의 배수입니다.

### 작은 예제로 검산하기

함수의 입력은 `values` 순서로 읽습니다. `solve([2, 4, 5])`에서 기대할 반환값은 `[0, 2]`입니다. 아래 과정을 따라가며 직접 구해 보세요.

## 3. 손으로 따라가기

[2,4,5]에서 첫 경계의 나머지 0을 기록합니다. 다음 두 나머지는 2와 0입니다. 경계 0과 2 사이 합은 6이고 3으로 나누어떨어집니다.

## 4. 구현

[참고 코드](solution.py)의 `solve(values)`를 사용합니다. 직접 실행할 때는 인자를 순서대로 담은 JSON 한 줄을 입력합니다. 연습문제에 제출할 때는 8절의 안내에 따라 문제별 입력과 출력으로 바꿉니다.

입력 `[[2,4,5]]` → 출력 `[0,2]`

저장소 루트에서 아래 코드를 실행해 기대값을 확인하세요.

<!-- RUNNABLE -->
```python
from tools.loader import load_solution

s = load_solution("lv1-elementary/06-number-theory/pigeonhole/solution.py")
assert s.solve([2, 4, 5]) == [0, 2]
```

## 5. 복잡도와 입력 크기 가이드

시간은 O(n), 공간은 O(n)입니다. 배열 한 칸에는 경계 하나만 보관합니다. n은 양수여야 합니다.

## 6. 자주 하는 실수

<details>
<summary>반례 실험 · 빈 누적 합을 빼도 충분할까요?</summary>

[1]은 경계 0을 빼면 비교할 쌍이 남지 않습니다. 빈 접두사와 빈 답 구간은 구분합니다.

</details>

## 7. 변형과 응용

법 m을 따로 주면 n≥m일 때 같은 보장이 성립합니다.

## 8. 연습문제

[문제별 입력 변환과 힌트](problems.md)

## 9. 다음 단계

[검증 코드](test_solution.py)에서 작은 입력의 답을 확인한 뒤 다음 조건을 바꿔 보세요. 나머지별 빈도로 모든 정답의 개수를 세어 보세요.
