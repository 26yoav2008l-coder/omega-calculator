from tokens_operands import *
from operators import (
    Operator,
    TildaOperator,
    BinaryOperator, UnaryOperator
)

def valid_characters(expression: str, operators: dict[str, type[Operator]], symbol: list) -> None:
    for char in expression:
        if char not in operators and char not in symbol and (not char.isdigit()):
            raise ValueError(f"Invalid character: {char}")

def valid_input(expression: list[str]) -> None:
    valid_num_sequence(expression)

def valid_num_sequence(expression: list) -> None:
    index: int = 0
    while index < len(expression) - 1:
        if isinstance(expression[index], Operand):
            if isinstance(expression[index + 1], Operand) or expression[index + 1] == '(':
                raise SyntaxError(f"between two operands there must be an operator: {expression[index]}")
            if index > 0 and (isinstance(expression[index - 1], Operand) or expression[index - 1] == ')'):
                raise SyntaxError(f"between two operands there must be an operator: {expression[index]}")
        index += 1

def valid_num(num: str) -> None:
    count = 0
    for char in num:
        if char == '.':
            count += 1
    if count > 1:
        raise ValueError(f"Invalid number: {num}")