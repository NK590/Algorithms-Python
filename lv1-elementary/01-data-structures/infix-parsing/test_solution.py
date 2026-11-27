"""우선순위·결합 방향·괄호 검증과 Python 구문 트리를 이용한 독립 비교."""
import ast
import io
import random

import pytest

from tools.loader import load_solution

solution = load_solution(__file__)


@pytest.mark.parametrize(("expression", "expected"), [
    ("A*(B+C)", "ABC+*"),
    ("A+B", "AB+"),
    ("A+B*C", "ABC*+"),
    ("A+B*C-D/E", "ABC*+DE/-"),
])
def test_boj_1918_examples(expression, expected, monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO(expression + "\n"))
    solution.main()
    assert capsys.readouterr().out == expected + "\n"


@pytest.mark.parametrize(("expression", "expected"), [
    ("A", "A"),
    ("(((A)))", "A"),
    ("A-B-C", "AB-C-"),
    ("A-(B-C)", "ABC--"),
    ("A/B*C", "AB/C*"),
    ("A/(B*C)", "ABC*/"),
    ("A*(B+C/D)-E", "ABCD/+*E-"),
    ("A+A*A", "AAA*+"),
])
def test_grouping(expression, expected):
    assert solution.infix_to_postfix(expression) == expected


@pytest.mark.parametrize("expression", [
    "", "()", "(A", "A)", ")A(", "AB", "A(B)", "(A)(B)", "A+", "-A", "A++B", "(A/)",
    "A B", "A+ B", "A+2", "A+b", "A+가",
])
def test_rejects_malformed_expression(expression):
    with pytest.raises(ValueError):
        solution.infix_to_postfix(expression)


def test_deep_parentheses_are_iterative():
    assert solution.infix_to_postfix("(" * 3000 + "Z" + ")" * 3000) == "Z"


def test_generated_expressions_against_python_syntax_tree():
    rng = random.Random(1918)
    symbols = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}

    def expression(leaves):
        if leaves == 1:
            return rng.choice("ABCDE")
        middle = rng.randrange(1, leaves)
        text = expression(middle) + rng.choice("+-*/") + expression(leaves - middle)
        return "(" + text + ")" if rng.randrange(2) else text

    def postorder(node):
        if isinstance(node, ast.Name):
            return node.id
        return postorder(node.left) + postorder(node.right) + symbols[type(node.op)]

    for _ in range(500):
        text = expression(rng.randint(1, 12))
        oracle = postorder(ast.parse(text, mode="eval").body)
        assert solution.infix_to_postfix(text) == oracle, text
