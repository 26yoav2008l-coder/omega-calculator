from tokens_operands import *

from operators import (
    Operator,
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
    FactorialOperator, BinaryOperator
)

OPERATORS: dict[str, type[Operator]]= {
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




def arrange_operators(expression: list) -> list[str]:
    operators_in_expression = []
    count = 0
    for char in expression:
        if char in OPERATORS.keys():
            count += 1
    while len(operators_in_expression) < count:
        max_level = 1
        for op in OPERATORS.keys():
            if op in expression and OPERATORS[op].get_level() > max_level:
                max_level = OPERATORS[op].get_level()
        new_expression = expression.copy()
        for char in expression:
            if char in OPERATORS.keys() and OPERATORS[char].get_level() == max_level:
                operators_in_expression.append(char)
                new_expression.pop(new_expression.index(char))
        expression = new_expression.copy()
    return operators_in_expression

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







