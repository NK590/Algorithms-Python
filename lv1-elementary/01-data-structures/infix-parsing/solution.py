"""괄호와 이항 사칙연산이 있는 중위 표기식을 후위 표기식으로 바꾼다."""

PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2}


def infix_to_postfix(expression: str) -> str:
    """공백 없는 식에서 A~Z 한 글자를 피연산자로 읽는다. 문법 오류면 ValueError."""
    operators = []
    output = []
    need_operand = True

    for token in expression:
        if need_operand:
            if token == "(":
                operators.append(token)
            elif "A" <= token <= "Z":
                output.append(token)
                need_operand = False
            else:
                raise ValueError("피연산자 또는 여는 괄호가 필요합니다.")
        elif token in PRECEDENCE:
            # 네 연산자가 모두 왼쪽 결합이므로 같은 우선순위도 먼저 꺼낸다.
            while operators and operators[-1] != "(" and PRECEDENCE[operators[-1]] >= PRECEDENCE[token]:
                output.append(operators.pop())
            operators.append(token)
            need_operand = True
        elif token == ")":
            while operators and operators[-1] != "(":
                output.append(operators.pop())
            if not operators:
                raise ValueError("닫는 괄호와 짝이 맞는 여는 괄호가 없습니다.")
            operators.pop()
        else:
            raise ValueError("이항 연산자 또는 닫는 괄호가 필요합니다.")

    if need_operand:
        raise ValueError("식이 비었거나 피연산자가 빠졌습니다.")
    while operators:
        token = operators.pop()
        if token == "(":
            raise ValueError("닫히지 않은 괄호가 있습니다.")
        output.append(token)
    return "".join(output)


def main() -> None:
    print(infix_to_postfix(input()))


if __name__ == "__main__":
    main()
