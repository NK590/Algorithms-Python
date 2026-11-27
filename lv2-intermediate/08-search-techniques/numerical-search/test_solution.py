"""근은 해석해, 선분 거리는 정사영, 정수 볼록 함수는 전수 탐색으로 대조한다."""
import io
import math
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


def test_bisection_handles_both_directions_and_endpoint_roots():
    for n in (0, 2, 5, 37, 100):
        expected = math.sqrt(n)
        for sign in (-1, 1):
            result = solution.bisect_root(lambda x: sign * (x * x - n), 0.0, 10.0)
            assert math.isclose(result, expected, abs_tol=1e-12)
    with pytest.raises(ValueError):
        solution.bisect_root(lambda x: x * x + 1, -1, 1)


def test_bisection_does_not_multiply_tiny_signs_or_stall_on_adjacent_floats():
    assert solution.bisect_root(lambda x: (x - 0.25) * 1e-260, 0, 1) == 0.25
    lo = 1.0
    hi = math.nextafter(lo, math.inf)
    assert solution.bisect_root(lambda x: (x - lo) - (hi - lo) / 2, lo, hi, 1e-100) in (lo, hi)
    assert solution.ternary_argmin(lambda x: -x, lo, hi, 1e-100) == hi


def test_sine_equation_official_and_constructed_roots():
    assert math.isclose(solution.sine_equation_root(1, 1, 20), 19.4417867100477812106, rel_tol=1e-9)
    for a, b, c in [(2, 1, 1), (100_000, 100_000, 1), (113, 113, 355), (1, 1, 100_000)]:
        result = solution.sine_equation_root(a, b, c)
        # 정답 허용 폭의 양 끝에서 f의 부호가 바뀌면 참근이 그 안에 있다.
        margin = max(1e-9, abs(result) * 1e-9)
        assert a * (result - margin) + b * math.sin(result - margin) <= c
        assert a * (result + margin) + b * math.sin(result + margin) >= c


def test_ternary_handles_endpoint_and_flat_minima():
    for left, right in [(-4, -4), (-1, 2), (5, 5), (-4, 5)]:
        def cost(x):
            return max(left - x, 0, x - right)

        x = solution.ternary_argmin(cost, -4, 5)
        assert cost(x) <= 1e-12
    assert solution.ternary_argmin(lambda x: x * x, 3.0, 3.0) == 3.0


def test_segment_distance_matches_clamped_orthogonal_projection():
    rng = random.Random(11664)
    for step in range(250):
        a, b, p = [[rng.randint(-1000, 1000) for _ in range(3)] for _ in range(3)]
        if step % 25 == 0:
            b = a
        v = [end - start for start, end in zip(a, b)]
        length2 = sum(d * d for d in v)
        if length2:
            proj = sum((point - start) * d for point, start, d in zip(p, a, v)) / length2
            t = min(1, max(0, proj))
        else:
            t = 0
        nearest = [start + t * d for start, d in zip(a, v)]
        assert math.isclose(solution.point_segment_distance(a, b, p), math.dist(nearest, p), abs_tol=1e-7)


def test_discrete_convex_leftmost_minimum_matches_exhaustion():
    rng = random.Random(8986)
    for _ in range(250):
        slopes = sorted(rng.randrange(-5, 6) for _ in range(rng.randrange(21)))
        values = [rng.randrange(15)]
        for delta in slopes:
            values.append(values[-1] + delta)
        assert solution.integer_convex_argmin(values.__getitem__, 0, len(slopes)) == values.index(min(values))
    assert solution.integer_convex_argmin(lambda x: 0, -5, 10) == -5


def test_pole_cost_exhaustion_and_official_examples():
    rng = random.Random(8987)
    for _ in range(130):
        poles = [0] + sorted(rng.sample(range(1, 32), rng.randrange(8)))
        expected = min(sum(abs(pos - i * gap) for i, pos in enumerate(poles)) for gap in range(1, 32))
        assert solution.minimum_pole_cost(poles) == expected
    assert solution.minimum_pole_cost([0, 4, 6, 9]) == 1
    assert solution.minimum_pole_cost([0, 5, 12, 15, 16, 22, 23]) == 11


@pytest.mark.parametrize(("data", "expected"), [
    ("0 0 0 1 1 1 2 2 2", 1.7320508076),
    ("0 0 0 10 10 10 5 5 5", 0.0),
    ("10 20 30 40 50 60 45 35 25", 28.2842712475),
    ("0 0 0 1 1 1 0 0 1", 0.8164965809),
    ("0 0 0 1 0 1 0 1 0", 1.0),
    ("0 0 0 1 1 1 7 6 5", 8.7749643874),
])
def test_11664_cli_official_examples(monkeypatch, capsys, data, expected):
    monkeypatch.setattr("sys.stdin", io.StringIO(data + "\n"))
    solution.main()
    assert math.isclose(float(capsys.readouterr().out), expected, rel_tol=1e-6, abs_tol=1e-6)
