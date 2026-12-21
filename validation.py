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

def empty_check(expression: list) ->None:
    for char in expression:
        if isinstance(char, Operand):
            return
    raise SyntaxError(f"No operands in expression: {expression}")

def check_binary_neighbors(expression: list[str], operators: dict[str, type[Operator]], index: int) -> None:
    if index == 0 or index == len(expression) - 1:
        raise SyntaxError(f"binary operator must receive two operands: {expression[index]}")
    char_before = expression[index - 1]
    char_after = expression[index + 1]
    if char_after in operators.keys():
        if not issubclass(operators[char_after], UnaryOperator):
             raise SyntaxError(
                f"binary operator {expression[index]} cannot be placed before another binary operator : {char_after} ")
        unary_cls: type[UnaryOperator] = operators[char_after]
        if unary_cls.get_associativity() == 'left' or unary_cls.get_level() < operators[expression[index]].get_level():
            raise SyntaxError(
                f"binary operator {expression[index]} cannot be placed before unary operator : {char_after} ")
    if char_before in operators.keys():
        if issubclass(operators[char_before],UnaryOperator):
            unary_cls: type[UnaryOperator] = operators[char_before]
            if unary_cls.get_associativity() == 'right' or unary_cls.get_level() < operators[expression[index]].get_level():
                raise SyntaxError(
                    f"binary operator {expression[index]} cannot be placed after unary operator : {char_before} ")

def one_tilde_only(expression: list[str], operators: dict[str, type[Operator]], index: int) -> None:
    count: int = 1
    while index + count < len(expression) and not isinstance(expression[index + count], Operand):
        if issubclass(operators[expression[index + count]], TildaOperator):
            raise SyntaxError(f"there cannot appear more than one tilda operator")
        count += 1
    if count + index == len(expression):
        raise SyntaxError(f"operator {expression[index]} must be assigned an operand")

def valid_num(num: str) -> None:
    count = 0
    for char in num:
        if char == '.':
            count += 1
    if count > 1:
        raise ValueError(f"Invalid number: {num}")