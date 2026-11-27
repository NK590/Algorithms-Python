"""함수 그래프의 순환 정점 판별 및 반복 합성. 직접 실행 형식은 백준 17435."""
from collections import deque
import sys


def cycle_members(successor: list[int]) -> list[bool]:
    """0부터 번호를 붙인 함수 그래프에서 각 정점이 사이클에 속하는지 돌려준다."""
    indegree = [0] * len(successor)
    for target in successor:
        indegree[target] += 1
    leaves = deque(v for v, degree in enumerate(indegree) if degree == 0)
    while leaves:
        target = successor[leaves.popleft()]
        indegree[target] -= 1
        if indegree[target] == 0:
            leaves.append(target)
    return [degree > 0 for degree in indegree]


class SuccessorJumps:
    """고정된 후속 정점 배열에서 최대 max_steps번의 이동을 전처리한다."""

    def __init__(self, successor: list[int], max_steps: int):
        if max_steps < 0:
            raise ValueError("최대 이동 횟수는 0 이상이어야 합니다")
        self.max_steps = max_steps
        self.levels = [successor.copy()]
        for _ in range(1, max_steps.bit_length()):
            previous = self.levels[-1]
            self.levels.append([previous[mid] for mid in previous])

    def jump(self, start: int, steps: int) -> int:
        """start에서 정확히 steps번 이동한 정점. 0번이면 제자리에 있다."""
        if not 0 <= steps <= self.max_steps:
            raise ValueError("이동 횟수가 전처리한 범위를 벗어났습니다")
        vertex = start
        level = 0
        while steps:
            if steps & 1:
                vertex = self.levels[level][vertex]
            steps >>= 1
            level += 1
        return vertex


def main() -> None:
    read = sys.stdin.readline
    int(read())  # 정점 수. 함수값은 1부터 주어진다.
    successor = [int(v) - 1 for v in read().split()]
    queries = [tuple(map(int, read().split())) for _ in range(int(read()))]
    jumps = SuccessorJumps(successor, max((steps for steps, _ in queries), default=0))
    for steps, start in queries:
        print(jumps.jump(start - 1, steps) + 1)


if __name__ == "__main__":
    main()
