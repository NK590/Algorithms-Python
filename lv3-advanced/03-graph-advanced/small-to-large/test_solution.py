"""매번 새 합집합을 만드는 모형과 비교하고, 원래 입력과 논리적 목적지의 소유권을 확인한다."""
import io
import random

from tools.loader import load_solution

solution = load_solution(__file__)


def test_random_joins_against_union_model():
    rng = random.Random(28277)
    for _ in range(80):
        n = rng.randint(2, 15)
        model = [{rng.randrange(12) for _ in range(rng.randrange(9))} for _ in range(n)]
        groups = solution.SetCollection(model)
        for _ in range(70):
            a, b = rng.sample(range(n), 2)
            model[a], model[b] = model[a] | model[b], set()
            groups.merge_into(a, b)
            assert [groups.size(i) for i in range(n)] == list(map(len, model))
            assert groups._sets == model


def test_same_input_container_duplicates_and_empty_reuse():
    original = {1, 2, 3}
    groups = solution.SetCollection([original, original, [3, 4, 5, 6], []])
    groups.merge_into(0, 1)
    assert groups.size(0) == 3 and groups.size(1) == 0
    groups.merge_into(1, 2)   # 빈 목표 번호가 큰 원본의 저장소를 받는다.
    groups.merge_into(0, 1)   # 두 집합에 모두 있던 3은 한 번만 남는다.
    groups.merge_into(0, 0)
    assert [groups.size(i) for i in range(4)] == [6, 0, 0, 0]
    assert original == {1, 2, 3}
    assert len({id(bucket) for bucket in groups._sets}) == 4


def test_boj_28277_sample(monkeypatch, capsys):
    sample = """3 11
2 5 1
3 2 4 7
4 8 5 2 6
2 1
2 2
2 3
1 1 3
2 1
2 3
1 2 3
2 2
1 2 1
2 1
2 2
"""
    monkeypatch.setattr("sys.stdin", io.StringIO(sample))
    solution.main()
    assert capsys.readouterr().out == "2\n3\n4\n5\n0\n3\n0\n7\n"
