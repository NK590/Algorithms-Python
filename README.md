# Algorithms-Python

파이썬의 조건문·반복문·함수·리스트를 배운 독자를 위한 PS/CP 알고리즘 교재입니다. 문제의 입력 크기에서 출발해 풀이를 고르고, 왜 맞는지 설명하고, 백준 문제에 적용하는 과정을 연습합니다.

*A Korean-language competitive programming textbook with Python implementations, tests, and practice problems from Baekjoon Online Judge.*

## 어디서 시작할까

| 지금 할 수 있는 일 | 시작점 |
|---|---|
| 파이썬으로 반복문을 쓸 수 있고 알고리즘 문제는 처음이다 | 작은 입력의 정답을 직접 구하고, 입력 크기를 늘리면 어느 풀이가 느려지는지 살펴봅니다. [Lv0 입문](lv0-basics/) |
| 알고리즘을 배운 적은 있지만 어떤 수준부터 복습할지 모르겠다 | 최근에 배운 레벨의 문제를 힌트 없이 풀고 막힌 지점부터 돌아갑니다. [레벨별 종합 복습](docs/reference-guide.md#단원-이름을-가리고-푸는-종합-복습) |
| 기본 문제를 풀 수 있고 대회에 대비하고 싶다 | 새 기출로 실력을 점검하거나, 필요한 분야의 선수 단원을 확인하고 심화 과정으로 들어갑니다. [실전 모의 대회 5회](docs/mock-contests.md) · [기출 종합 평가](docs/contest-review.md) · [Lv4](lv4-expert/) · [Lv5](lv5-master/) |

## 목표별로 공부하기

[주간 학습 경로 7개](docs/paths/)에서 주당 시간에 맞춰 필수 단원과 백준 문제를 고르세요.

| 입문과 코딩 테스트 | 단계별 도전 | 대회 준비 |
|---|---|---|
| [PS 입문 4주](docs/paths/intro.md) · [기업 코딩 테스트 8주](docs/paths/coding.md) | [Gold 12주](docs/paths/gold.md) · [Platinum 20주](docs/paths/platinum.md) · [Diamond 이상 40주 이상](docs/paths/diamond.md) | [KOI 24주](docs/paths/koi.md) · [ICPC 32주](docs/paths/icpc.md) |

- 식과 증명이 어렵다면 [수학 부록 10장](docs/mathematics/)에서 선수 개념을 확인하세요.
- 탐색 순서와 자료구조 변화는 [단계별 그림 10종](docs/visuals/)으로 따라갈 수 있습니다.
- 직접 푼 뒤 [백준 풀이 실습 50편](docs/worked/)에서 접근법과 반례를 비교하세요.
- 제출이 틀리거나 느리다면 [오답 재현과 스트레스 테스트](docs/debugging.md)로 원인을 좁혀 보세요.

기본 과정은 Lv0~3입니다. 각 장에서 작은 예제를 손으로 풀고, 참고 구현과 비교한 뒤 백준 연습문제로 넘어갑니다. 분야별로 무엇을 할 수 있게 되는지는 [1판 학습 목표](ROADMAP.md#1판-학습-목표)에서 확인하세요. 스택과 BFS를 익혔다면 [문제 모델링과 자료구조 응용](ROADMAP.md#문제-모델링과-자료구조-응용)에서 수식 파싱부터 이어 읽을 수 있습니다.

각 단원 6절의 **반례 실험**에서 먼저 답을 예상하고 해설을 펼쳐 보세요. 풀이를 고르기 어렵다면 [조건을 바꿔 고르는 여섯 가지 연습](docs/problem-to-algorithm.md#조건을-바꿔-고르는-여섯-가지-연습)에서 출발하세요.

회의의 개수와 가치, 격자의 조회와 갱신처럼 조건 하나가 달라지는 두 문제를 나란히 풀어 보세요. [조건을 바꿔 다시 풀기](ROADMAP.md#조건을-바꿔-다시-풀기)

상위권 연습에서는 모든 부분집합의 정보를 한꺼번에 합산하거나, 같은 회문이 겹쳐 나타나는 횟수를 추적합니다. 작은 입력으로 먼저 풀 수 있는 두 예제와 선수 단원을 [시뮬레이션에서 상위권 문제까지](ROADMAP.md#시뮬레이션에서-상위권-문제까지)에 모았습니다.

## 레벨

레벨은 선수 지식과 구현 복잡도를 기준으로 한 학습 순서입니다. Bronze부터 Ruby까지의 이름은 단계 구분용 표기이며, 외부 사이트의 문제 등급과 일대일로 대응하지 않습니다. 표의 숫자는 지금까지 추가된 개념 수입니다.

<!-- INDEX:START -->
| 레벨 | 이름 | 난이도 표기 | 개념 | `stub` | `migrated` | `draft` | `done` | 목표 |
|---|---|---|---:|---:|---:|---:|---:|---|
| [Lv0](lv0-basics/) | 입문 | Bronze | 14 | 0 | 0 | 0 | 14 | 입출력과 구현, 완전 탐색으로 쉬운 문제를 푼다 |
| [Lv1](lv1-elementary/) | 기초 | Silver | 46 | 0 | 0 | 0 | 46 | 기본 자료구조와 정렬·탐색, DFS/BFS, DP·그리디 입문을 익힌다 |
| [Lv2](lv2-intermediate/) | 중급 | Gold | 48 | 0 | 0 | 0 | 48 | 최단 경로·위상 정렬 같은 그래프 알고리즘과 DP 심화를 익힌다 |
| [Lv3](lv3-advanced/) | 고급 | Platinum | 49 | 0 | 0 | 0 | 49 | 구간 질의 자료구조, 고급 그래프(SCC·플로우), 문자열·기하 도구를 익힌다 |
| [Lv4](lv4-expert/) | 최상급 | Diamond | 44 | 0 | 0 | 0 | 44 | 트리 분해, 영속·고급 자료구조, FFT, 정수론 심화 등 대회 상위권 도구를 다룬다 |
| [Lv5](lv5-master/) | 마스터 | Ruby | 22 | 0 | 0 | 0 | 22 | 링크-컷 트리, 블로섬, 다항식 연산 등 논문·대회 해설 수준의 최상위 알고리즘을 다룬다 |
<!-- INDEX:END -->

각 레벨 목차에는 개념별 시간 복잡도와 선수 단원이 있습니다. 전체 단원 사이의 관계는 [선행 관계도](ROADMAP.md#개념-선행-관계)에 표시했습니다.

### 상태 표기

| 상태 | 의미 |
|---|---|
| `stub` | 개념 설명만 있고 구현 코드는 없음 |
| `migrated` | 기존 코드·설명을 새 구조로 옮겨 둔 상태 (문서 템플릿 미적용) |
| `draft` | 문서 템플릿에 맞춰 작성 중 |
| `done` | 상태·정당성·검산 설명, 구현, 실행되는 테스트, 학습 포인트가 있는 문제 목록을 갖춤 |

223개 단원에 설명·참고 구현·테스트와 백준 추천 1,051건을 실었습니다. 같은 문제를 여러 관점에서 다룬 경우를 합치면 서로 다른 문제 823개입니다. 문제별로 필요한 입출력 변환과 추가 연산은 연습 목록에서 확인할 수 있습니다. [검증 이력](ROADMAP.md#검증과-보강-이력)

## 저장소 구조

```
.
├── lv0-basics/ … lv5-master/       # 레벨별 폴더
│   └── NN-<그룹>/                   # 토픽 그룹 (정렬, 최단 경로 …) + 알고리즘 비교표
│       └── <개념>/                  # README.md · solution.py · test_solution.py · problems.md
├── docs/
│   ├── paths/                       # 목표별 주간 학습 경로
│   ├── mathematics/                 # 수학 부록
│   ├── worked/                      # 백준 풀이 실습과 검산
│   ├── visuals/                     # SVG와 단계별 실습
│   ├── debugging.md                 # 오답 재현과 스트레스 테스트
│   ├── python-for-ps.md             # 파이썬으로 PS 하기 (입출력, 재귀, PyPy, 함정)
│   ├── complexity-cheatsheet.md     # 입력 크기 → 허용 복잡도, 내장 연산 시간 복잡도
│   ├── problem-to-algorithm.md      # 문제 신호 → 알고리즘 가이드
│   ├── algorithm-reading-guide.md  # 상태·전이·정당성·복잡도를 읽는 법
│   ├── reference-guide.md          # 백준 제출 형식과 레벨별 종합 복습
│   ├── mock-contests.md            # 5회분의 시간제 모의 대회와 문제별 복기
│   ├── contest-review.md           # 단원 연습과 겹치지 않는 올림피아드·ICPC 기출
│   └── TEMPLATE/                    # 새 개념 문서 템플릿
├── tools/                           # 목차·그림 생성, 검증, 코드 내보내기, 스트레스 테스트
├── ROADMAP.md                       # 전체 커리큘럼과 개념 선행 관계
└── CONTRIBUTING.md                  # 새 개념 추가 방법
```

## 학습하는 법

1. 처음이라면 [알고리즘 설명을 읽는 법](docs/algorithm-reading-guide.md), [파이썬으로 PS 하기](docs/python-for-ps.md), [복잡도 치트시트](docs/complexity-cheatsheet.md)를 먼저 읽어 보세요.
2. 자신의 레벨에서 시작해 그룹 단위로 읽습니다. 각 개념 문서의 `prerequisites`가 먼저 알아야 할 개념입니다.
3. 개념을 읽은 뒤 `problems.md`의 추천 순서를 따라 연습합니다. [사이트 이용 안내](docs/reference-guide.md)에서 원문과 참고 구현의 입력·출력 차이를 확인하세요.
4. 문제를 풀다 막히면 [문제 신호 → 알고리즘 가이드](docs/problem-to-algorithm.md)로 후보를 좁혀 보세요.
5. 한 레벨을 마치면 [종합 복습](docs/reference-guide.md#단원-이름을-가리고-푸는-종합-복습)에서 단원 힌트 없이 문제를 골라 풀어 보세요.

## 직접 실행하기

개발과 CI의 기준은 **Python 3.12**입니다. 테스트 의존성은 `requirements-dev.txt`에 고정합니다. 알고리즘 구현은 표준 라이브러리만 사용합니다.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python tools/gen_index.py --check           # 구성·설명·링크·앵커·목차 검증
python -m compileall -q tools lv*/          # 구문 검사
python -m pytest -q                        # 구현·도구·실행 가능한 문서 예제
```

Windows에서는 `source` 대신 `.venv\Scripts\activate`를 사용합니다. 개념별 `solution.py`의 직접 실행 형식은 해당 문서의 4절에 설명돼 있습니다. 입력을 읽는 예제는 표준 입력도 함께 제공해야 합니다.

외부 페이지의 응답 확인은 `python tools/check_external_links.py`로 별도 실행합니다. 로그인·요청 제한·네트워크 차단을 삭제된 링크와 구분합니다.

새 개념을 추가하려면 [CONTRIBUTING](CONTRIBUTING.md)을 참고하세요.
