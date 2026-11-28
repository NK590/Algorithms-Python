"""카드를 실제로 배분하는 게임 트리와 최종 점수·점수 차를 독립적으로 대조한다."""
from itertools import product
from pathlib import Path
import random
import subprocess
import sys

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def play_every_move(cards, first=0, second=0, first_turn=True):
    """점수 차 점화식 없이 각 사람이 자신의 최종 점수가 가장 큰 가지를 고른다."""
    if not cards:
        return first, second
    outcomes = []
    for card, rest in [(cards[0], cards[1:]), (cards[-1], cards[:-1])]:
        if first_turn:
            outcomes.append(play_every_move(rest, first + card, second, False))
        else:
            outcomes.append(play_every_move(rest, first, second + card, True))
    return max(outcomes, key=lambda scores: scores[0 if first_turn else 1])


def assert_matches_game_tree(cards):
    scores = play_every_move(cards)
    assert sum(scores) == sum(cards)
    assert solution.optimal_score_difference(cards) == scores[0] - scores[1]
    assert solution.first_player_score(cards) == scores[0]


def test_all_small_card_rows_and_random_longer_rows():
    for size in range(6):
        for cards in product((-3, 0, 4), repeat=size):
            assert_matches_game_tree(list(cards))
    rng = random.Random(11062)
    for _ in range(120):
        cards = [rng.randint(-10, 15) for _ in range(rng.randint(0, 9))]
        assert_matches_game_tree(cards)


def test_greedy_trap_ties_and_boundaries():
    cards = [8, 15, 3, 7]
    assert solution.optimal_score_difference(cards) == 11
    assert solution.first_player_score(cards) == 22
    assert cards == [8, 15, 3, 7]
    assert solution.first_player_score([]) == 0
    assert solution.first_player_score([-5]) == -5
    assert solution.optimal_score_difference([3, 3]) == 0
    assert solution.first_player_score([7] * 1000) == 3500


def stone_tree(stones, moves, first_turn=True):
    """가능한 모든 게임의 승자를 계산한다. 반환값은 선공이 이기는지다."""
    children = [
        stone_tree(stones - move, moves, not first_turn)
        for move in moves if move <= stones
    ]
    if not children:
        return not first_turn
    return any(children) if first_turn else all(children)


def test_winning_move_itself_leads_to_loss_for_opponent():
    for moves in [(), (1,), (2, 4), (1, 3, 4), (5, 2, 3)]:
        for stones in range(13):
            choice = solution.winning_take(stones, moves)
            assert (choice is not None) == stone_tree(stones, moves)
            if choice is not None:
                assert choice in moves and choice <= stones
                assert not stone_tree(stones - choice, moves)
    with pytest.raises(ValueError):
        solution.winning_take(9, (0, 3))
    with pytest.raises(ValueError):
        solution.winning_take(-1, (1,))


def test_official_cli_sample():
    program = Path(__file__).with_name("solution.py")
    source = "2\n4\n1 2 5 2\n9\n1 1 1 1 2 2 2 2 2\n"
    run = subprocess.run([sys.executable, program], input=source, text=True,
                         capture_output=True, check=True)
    assert run.stdout.splitlines() == ["6", "8"]
