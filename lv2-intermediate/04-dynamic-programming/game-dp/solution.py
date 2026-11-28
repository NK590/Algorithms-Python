"""두 사람이 최적으로 움직일 때의 점수 차와 승리 수. 직접 실행 형식은 백준 11062."""
import sys


def optimal_score_difference(cards: list[int]) -> int:
    """양 끝 중 한 장씩 모두 가져가는 게임에서 선공 점수에서 후공 점수를 뺀 값."""
    if not cards:
        return 0
    difference = cards.copy()  # 카드 한 장이면 현재 차례의 사람이 가져간다.
    for left in range(len(cards) - 2, -1, -1):
        for right in range(left + 1, len(cards)):
            take_left = cards[left] - difference[right]        # D(left+1, right)
            take_right = cards[right] - difference[right - 1]  # D(left, right-1)
            difference[right] = max(take_left, take_right)
    return difference[-1]


def first_player_score(cards: list[int]) -> int:
    """위 게임의 선공 점수. 두 사람의 최종 점수를 더하면 항상 카드 전체의 합이다."""
    return (sum(cards) + optimal_score_difference(cards)) // 2


def winning_take(stones: int, moves: tuple[int, ...]) -> int | None:
    """한 더미에서 지정한 양만큼 빼고 둘 수 없으면 지는 게임. 승리 수 하나 또는 None."""
    if stones < 0 or any(move <= 0 for move in moves):
        raise ValueError("돌 수는 0 이상, 한 번에 가져갈 수 있는 수는 양수여야 합니다")
    choice = [None] * (stones + 1)
    for remaining in range(1, stones + 1):
        for move in moves:
            if move <= remaining and choice[remaining - move] is None:
                choice[remaining] = move
                break
    return choice[stones]


def main() -> None:
    read = sys.stdin.readline
    for _ in range(int(read())):
        read()  # 카드 개수. 다음 줄에 해당 개수의 카드가 왼쪽부터 주어진다.
        cards = list(map(int, read().split()))
        print(first_player_score(cards))


if __name__ == "__main__":
    main()
