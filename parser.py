from tokens_operands import *

from operators import (
    AddOperator,
    AvgOperator,
    DivideOperator,
    MaxOperator,
    MinOperator,
    ModuloOperator,
    MultiplyOperator,
    PowerOperator,
    SubOperator,
    UnaryMinusOperator,
    FactorialOperator

)

OPERATORS: dict[str, type] = {
    "+": AddOperator,
    "-": SubOperator,
    "*": MultiplyOperator,
    "/": DivideOperator,
    "^": PowerOperator,
    "%": ModuloOperator,
    "&": MaxOperator,
    "@": MinOperator,
    "$": AvgOperator,
    "!":FactorialOperator,
}
symbol = ('(',')','.',' ')

def find_sub_expression(expression: list) -> tuple[int, int]:
    if '(' in expression and not ')' in expression:
        raise ValueError(f"Invalid character: not matching parentheses")
    elif '(' not in expression and ')' in expression:
        raise ValueError(f"Invalid character: not matching parentheses")
    else:
        index_close = expression.index(')')
        expression = expression[:index_close]
        if '(' not in expression:
            raise ValueError("Invalid character: not matching parentheses")
        expression = expression[::-1]
        index_open = index_close - 1 - expression.index("(")
        return index_open, index_close

def convert_char_to_tokens(expression: list[str]) -> list:
    tokens = []
    num_str = ""
    for char in expression:
        if char.isdigit() or char == ".":
            num_str += char
        else:
            if num_str:
                tokens.append(Operand(float(num_str)))
                num_str = ""
            tokens.append(char)

    if num_str:
        tokens.append(Operand(float(num_str)))
    return tokens
