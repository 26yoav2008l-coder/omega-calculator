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



def valid_num(num: str) -> None:
    count = 0
    for char in num:
        if char == '.':
            count += 1
    if count > 1:
        raise ValueError(f"Invalid number: {num}")