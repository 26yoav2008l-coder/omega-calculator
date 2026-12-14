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
    "$": MaxOperator,
    "&": MinOperator,
    "@": AvgOperator,
    "!":FactorialOperator,
}
symbol = ('(',')','.',' ')

def main() -> None:
    expression = input("Enter an expression to calculate: ")
    while 'END' not in expression:
        try:
            result = parse(expression)
        except ValueError as e:
            print(f"Invalid expression: {e}")
            return
        print(result)
        print('enter another expression, or "END" to end run')
        expression = input("Enter an expression to calculate: ")

def parse(expression: str) -> float:
    valid_input(expression)
    expression = list(expression.replace(" ",""))
    expression = convert_char_to_tokens(expression)
    while '(' in expression:
        index_open, index_close = find_sub_expression(expression.copy())
        sub_result = convert_sub_to_one_operand(expression[index_open + 1 : index_close])
        del expression[index_open: index_close + 1]
        expression.insert(index_open, sub_result)
    if not '(' in expression and not ')' in expression:
        return convert_sub_to_one_operand(expression).evaluate()
    raise ValueError(f"Invalid character: not matching parentheses")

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


def convert_sub_to_one_operand(expression: list) -> Token:
    if len(expression) == 0:
        raise ValueError(f"syntax: no expression between parentheses")
    operators_in_expression = arrange_operators(expression)
    length = len(operators_in_expression)
    for _ in range(length):
        op_symbol = operators_in_expression.pop(0)
        op_class = OPERATORS[op_symbol]
        index_operator = expression.index(op_symbol)
        if issubclass(op_class, BinaryOperator):
            token_1 = expression[index_operator - 1]
            token_2 = expression[index_operator + 1]
            new_token = OPERATORS[op_symbol](token_1,token_2)
            del expression[index_operator - 1 : index_operator + 2]
            expression.insert(index_operator - 1, new_token)
        else:
            pass
    return Operand(expression[0].evaluate())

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


def valid_input(expression: str) -> None:
    for char in expression:
        if char not in OPERATORS and char not in symbol and (not char.isdigit()):
            raise ValueError(f"Invalid character: {char}")

main()