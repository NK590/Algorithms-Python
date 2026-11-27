"""하루짜리 작업의 마감일을 지키면서 보상 합을 최대화한다. CLI는 백준 13904 형식."""
import heapq
import sys
from collections.abc import Sequence


def max_reward(jobs: Sequence[tuple[int, int]]) -> int:
    """마감일순으로 후보를 모으고, 가능한 작업 수를 넘길 때 가장 작은 보상을 뺀다."""
    rewards = []
    for deadline, reward in sorted(jobs, key=lambda job: job[0]):
        if deadline < 1 or reward <= 0:
            continue
        heapq.heappush(rewards, reward)
        if len(rewards) > deadline:
            heapq.heappop(rewards)
    return sum(rewards)


def schedule_jobs(jobs: Sequence[tuple[int, int]]) -> tuple[int, list[tuple[int, int]]]:
    """(마감일, 보상) 목록에서 최적 보상과 날짜순 (날짜, 입력 인덱스) 목록을 돌려준다."""
    pending = sorted(
        (deadline, reward, index)
        for index, (deadline, reward) in enumerate(jobs)
        if deadline >= 1 and reward > 0
    )
    available = []
    selected = []
    total = 0

    # k개의 작업만 있으면 모든 일정을 앞당겨 1~k일 안에 배치할 수 있다.
    for day in range(len(pending), 0, -1):
        while pending and pending[-1][0] >= day:
            _, reward, index = pending.pop()
            heapq.heappush(available, (-reward, index))
        if available:
            negative_reward, index = heapq.heappop(available)
            total -= negative_reward
            selected.append((day, index))

    selected.reverse()
    return total, selected


def main() -> None:
    read = sys.stdin.buffer.readline
    count = int(read())
    jobs = []
    for _ in range(count):
        deadline, reward = map(int, read().split())
        jobs.append((deadline, reward))
    print(max_reward(jobs))


if __name__ == "__main__":
    main()
