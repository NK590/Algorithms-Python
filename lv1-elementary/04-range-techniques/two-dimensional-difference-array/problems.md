# 연습문제 — 2차원 차분 배열

| # | 문제 | 유형 | 배울 점 |
|---|---|---|---|
| 1 | [백준 1531 투명](https://acmicpc.net/problem/1531) | 양 끝 포함, 개수 세기 | 1부터 세는 칸 (x1,y1)부터 (x2,y2)까지를 0부터 세는 경계 `[x1−1,x2) × [y1−1,y2)`로 바꾼다. 종이가 M장 **초과**인 칸을 센다. 100×100이라 직접 칠한 결과와 비교할 수 있다. |
| 2 | [백준 17037 Painting the Barn (Silver)](https://acmicpc.net/problem/17037) | 네 모서리 갱신 | 좌표가 단위 칸의 경계를 가리킨다. 각 직사각형에 +1을 적용한 뒤 정확히 K겹인 칸을 센다. 이 단원의 CLI를 그대로 사용할 수 있다. |
| 3 | [백준 10107 Tinted Glass Window](https://acmicpc.net/problem/10107) | 가중 갱신과 좌표 압축 | 유리마다 다른 농도를 더한다. 좌표가 10억까지 커질 수 있어 양 축을 먼저 압축하고, 농도 합이 T 이상인 압축 칸들의 실제 넓이를 합한다. [좌표 압축](../../../lv2-intermediate/08-search-techniques/coordinate-compression/)을 익힌 뒤 풀 수 있다. |
