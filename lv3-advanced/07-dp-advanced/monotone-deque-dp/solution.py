"""단조 덱으로 이동하는 구간의 DP 후보를 관리한다. CLI는 백준 15678 형식이다."""

from collections import deque
from collections.abc import Sequence
from itertools import chain
import sys


def max_jump_score(scores: Sequence[int], max_jump: int) -> int:
    """거리 제한을 지켜 한 곳 이상 방문했을 때의 최대 점수를 반환한다."""
    if not scores or max_jump < 1:
        raise ValueError("징검다리가 하나 이상이고 점프 거리는 양수여야 합니다.")

    candidates: deque[tuple[int, int]] = deque()
    best = scores[0]
    for i, score in enumerate(scores):
        while candidates and candidates[0][0] < i - max_jump:
            candidates.popleft()
        previous = candidates[0][1] if candidates else 0
        current = score + max(0, previous)
        best = max(best, current)

        while candidates and candidates[-1][1] <= current:
            candidates.pop()
        candidates.append((i, current))
    return best


def max_mowing_efficiency(efficiencies: Sequence[int], max_run: int) -> int:
    """최대 max_run마리까지 연속해서 고를 때 얻는 최대 효율을 반환한다."""
    if max_run < 0:
        raise ValueError("연속 선택 제한은 음수가 될 수 없습니다.")

    # 첫 소 앞과 마지막 소 뒤에 효율이 0인 미선택 위치를 둔다.
    skipped = deque([(0, 0)])
    total = 0
    for i, efficiency in enumerate(chain(efficiencies, (0,)), 1):
        total += efficiency
        while skipped[0][0] < i - max_run - 1:
            skipped.popleft()
        loss = efficiency + skipped[0][1]
        while skipped and skipped[-1][1] >= loss:
            skipped.pop()
        skipped.append((i, loss))
    return total - loss


def main() -> None:
    tokens = iter(map(int, sys.stdin.read().split()))
    n, max_jump = next(tokens), next(tokens)
    scores = [next(tokens) for _ in range(n)]
    print(max_jump_score(scores, max_jump))


if __name__ == "__main__":
    main()
