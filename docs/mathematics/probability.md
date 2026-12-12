# 조건부 확률과 기댓값

사건이 독립이 아니어도 기댓값을 더할 수 있을까?

## 풀이의 근거

사건 B가 일어났을 때 A의 확률은 P(A∩B)/P(B)입니다. 분모는 양수여야 합니다. 독립이라면 P(A∩B)=P(A)P(B)입니다. 기댓값은 결과와 확률의 곱의 합입니다. 이 합을 항별로 분리하면 독립 여부와 관계없이 E[X+Y]=E[X]+E[Y]를 얻습니다.

## 손으로 확인하기

빨간 공 2개, 파란 공 1개에서 복원 없이 두 개를 뽑습니다. 첫 공이 빨강이면 다음 빨강 확률은 1/2입니다. 두 개 모두 빨강일 확률은 2/3×1/2=1/3입니다. 각 위치의 빨강 지시변수는 대칭성으로 평균 2/3이므로 빨간 공 개수의 기댓값은 4/3입니다.

<!-- RUNNABLE -->
```python
from fractions import Fraction
from itertools import permutations
assert sum(Fraction(pair.count("R"), 6) for pair in permutations("RRB", 2)) == Fraction(4, 3)
```

## 주의할 점

같은 색 공도 물리적으로는 서로 다른 표본입니다. 색 문자열 세 종류에 무조건 같은 확률을 주면 일반적으로 틀립니다.

## 확인 문제

동전을 한 번 던져 앞면 지시변수 X와 뒷면 지시변수 Y를 정합니다. 두 변수는 독립인가요?

<details>
<summary>풀이 확인</summary>

공정한 동전이라면 동시 발생 확률 0과 주변 확률 곱 1/4이 다릅니다. 그래도 X+Y=1입니다.

</details>

[부록 목차](README.md) · [연결 단원](../../lv3-advanced/07-dp-advanced/expected-value-dp/)
