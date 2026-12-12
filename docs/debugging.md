# 오답을 재현하고 고치는 실습

[Python 실행 환경과 입출력](python-for-ps.md) · [비용 추정표](complexity-cheatsheet.md) · [스트레스 테스트 코드](../tools/stress_test.py)

## 판정에서 가설로

| 판정 | 맨 먼저 남길 정보 | 다음 실험 |
|---|---|---|
| WA | 입력, 기대 출력, 실제 출력, 처음 달라진 상태 | 경계 포함 여부, 빈 구간, 중복값, 음수, 1부터 시작하는 번호를 차례로 확인한다. |
| TLE | 입력 크기별 반복 횟수와 시간 | N을 두 배로 늘리고 반복문 안의 슬라이스, 정렬, 앞쪽 삭제, 힙 중복을 각각 분리해 잰다. |
| MLE | 가장 큰 표의 원소 수, 객체 종류와 사본 수 | 2차원 DP를 두 행으로 바꾸거나 입력 전체를 보관하는 코드를 한 줄씩 읽게 바꾼다. |
| RE | 예외 종류와 마지막 호출 위치 | 범위를 벗어난 인덱스, 비어 있는 힙, 0으로 나누기, 깊은 재귀를 최소 입력으로 재현한다. |

예컨대 1부터 N까지 포함하는 합에서 `range(1, n)`을 썼다면 N=1만으로 틀린다. 음의 인덱스는 Python에서 유효해 예외가 생기지 않을 수 있으므로 범위 불변식을 직접 단언한다.

## 실습 1 · 반례를 줄이고 고정하기

[백준 12015](https://acmicpc.net/problem/12015)는 엄격히 증가하는 부분 수열을 찾는다. [생성기](../tools/stress_example/generator.py)는 중복 수를 자주 뽑고 [검산 코드](../tools/stress_example/oracle.py)는 작은 수열에서 모든 부분집합을 확인한다. 저장소 루트에서 아래를 실행한다.

```bash
python tools/stress_test.py tools/stress_example/generator.py tools/stress_example/oracle.py tools/stress_example/wrong.py --seed 42
```

[오답 코드](../tools/stress_example/wrong.py)는 일부러 같은 수를 통과시킨다. 첫 실패에서 종료 코드 1과 새 디렉터리 경로가 나온다. `original.in`은 최초 입력, `case.in`은 줄인 입력이다. `expected.txt`, `actual.txt`, `stderr.txt`와 `run.json`에서 결과, 예외, 시드, 반복 번호를 비교한다. 재현할 때는 출력된 디렉터리에서 `python 경로/solution.py < case.in`으로 실행한다.

시드 42의 첫 입력은 11개 값이다. 수를 한 개씩 빼고 값을 1로 낮추면 두 수 1, 1만 남는다. 두 번째 1이 꼬리 배열의 첫 칸을 대체해야 하는데 끝에 추가된다. **같은 값 이상인 첫 위치**를 찾도록 바꾸자. 같은 시드로 수정 결과를 확인한 뒤 시드를 바꿔 다시 돌린다.

```bash
python tools/stress_test.py tools/stress_example/generator.py tools/stress_example/oracle.py lv2-intermediate/04-dynamic-programming/lis/solution.py --cases 30 --seed 42
```

<!-- RUNNABLE -->
```python
from bisect import bisect_left, bisect_right

assert bisect_right([1], 1) == 1
assert bisect_left([1], 1) == 0
```

## 실습 2 · 자기 문제에 적용하기

1. 생성기에서 `generate(rng)`가 유효한 표준 입력 문자열 하나를 반환하도록 한다. 난수는 전달받은 rng에서 뽑는다. 그래프라면 사슬, 별, 한 정점, 분리된 성분을 가능한 범위 안에서 섞는다.
2. 독립적인 완전탐색을 작성한다. 풀이와 정답 코드가 인덱스 변환 함수를 공유하면 둘이 똑같이 틀릴 수 있다. 정답 코드가 실패하면 도구는 종료 코드 2로 알린다.
3. 선택 함수 `shrink(data)`에서 유효한 더 작은 입력을 차례로 yield한다. 간선을 지웠다면 헤더의 간선 수도 바꾼다. 같은 실패 유형이 유지되며 길이가 줄거나 같은 길이에 사전순으로 앞선 후보만 채택한다. 기본 60개까지 시도하며 전역 최소를 보장하지 않는다. `--shrink 0`은 축소를 생략한다.
4. 반례와 올바른 출력을 단원 테스트에 고정한다. 로컬 도구는 공백으로 나눈 토큰을 비교한다. 공백 자체가 답이거나 오차 허용, 복수 정답, 구성 문제라면 문제별 판정 함수를 따로 작성한다.

생성기는 현재 프로세스, 정답과 풀이는 별도 프로세스에서 실행한다. 직접 검토한 코드만 사용한다. 무한 출력이나 자식 프로세스 생성을 막는 격리 채점기가 아니다.

## 실습 3 · 시간과 메모리 읽기

- `--timeout 2`와 `--oracle-timeout 5`는 프로세스 시작을 포함한 각각의 초 단위 제한이다. 출력의 최대 시간은 풀이 프로세스 기준이다. 채점기와 실행 환경이 다르므로 시간 초과가 반복되는 입력은 축소를 끄고 여러 번 따로 잰다.
- Linux에서 `--memory-mb 256`은 가상 주소 공간을 MiB 단위로 제한한다. 실제 상주 메모리와 다르다. `MemoryError`는 `MLE?`로 기록한다. 강제 종료나 인터프리터 초기화 실패는 RE일 수도 있다.
- `--python pypy3`는 PyPy가 설치된 환경에서 풀이 쪽만 바꾼다. 짧은 테스트의 시작 시간과 큰 입력에서 JIT가 작동한 뒤의 성능을 나누어 본다. 가상 주소 공간 제한은 JIT 자체에도 영향을 준다.
- 같은 입력을 고정하고 `python -m cProfile -s cumulative main.py < case.in`으로 호출 비용을 살핀다. 아래는 파이썬 할당의 최댓값을 재는 예다. 네이티브 라이브러리를 포함한 전체 상주 메모리와는 차이가 있다.

<!-- RUNNABLE -->
```python
import tracemalloc

tracemalloc.start()
table = [bytearray(1000) for _ in range(100)]
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
assert peak >= current >= 100_000
```

디버깅 로그는 표준 오류로 분리하고, 제출 직전에는 로그와 프로파일링을 끈 상태에서 예제와 반례를 다시 실행한다.
