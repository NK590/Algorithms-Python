"""작은 문자열의 모든 부분 문자열을 직접 뒤집어 노드, 접미 링크, 등장 횟수를 검산한다."""
from collections import Counter
import io
from itertools import product
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def oracle(text):
    counts = Counter()
    for start in range(len(text)):
        for end in range(start + 1, len(text) + 1):
            sub = text[start:end]
            if sub == sub[::-1]:
                counts[sub] += 1
    return counts


def check_tree(tree, text):
    expected = oracle(text)
    actual = tree.occurrence_counts()
    names = {1: ""}
    for node in tree.nodes():
        start, end = tree.first_span(node)
        name = text[start:end]
        assert text.find(name) == start
        assert name not in names.values()
        assert tree.length[node] == len(name)
        suffix = next((name[i:] for i in range(1, len(name)) if name[i:] == name[i:][::-1]), "")
        assert names[tree.suffix_link[node]] == suffix
        names[node] = name

    assert {names[v]: actual[v] for v in tree.nodes()} == expected
    assert actual[0] == actual[1] == 0
    assert len(tree.nodes()) <= len(text)
    assert names[tree.last] == max((s for s in expected if text.endswith(s)), key=len, default="")
    assert tree.max_length_times_occurrences() == max((len(s) * k for s, k in expected.items()), default=0)


def test_all_binary_texts_up_to_length_seven():
    for n in range(8):
        for chars in product("ab", repeat=n):
            text = "".join(chars)
            check_tree(solution.PalindromicTree(text), text)


def test_random_online_extensions_after_query():
    rng = random.Random(10066)
    for _ in range(65):
        tree = solution.PalindromicTree()
        text = ""
        for _ in range(rng.randint(1, 18)):
            char = rng.choice("a가🟢")
            text += char
            previous = len(tree.nodes())
            assert tree.append(char) == tree.last
            assert len(tree.nodes()) - previous in (0, 1)
            check_tree(tree, text)


def test_repeated_text_and_score_beyond_32_bits():
    n = 100_000
    tree = solution.PalindromicTree("a" * n)
    assert len(tree.nodes()) == n
    assert tree.max_length_times_occurrences() == (n + 1) ** 2 // 4


def test_invalid_character_and_root_span():
    tree = solution.PalindromicTree("aba")
    for char in ("", "ab"):
        with pytest.raises(ValueError):
            tree.append(char)
    with pytest.raises(ValueError):
        tree.first_span(1)
    check_tree(tree, "aba")


def test_main_official_sample(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("abacaba\n"))
    solution.main()
    assert capsys.readouterr().out == "7\n"
