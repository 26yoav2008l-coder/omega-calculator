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
    FactorialOperator,
    MinusSignOperator,
    TildaOperator,
    SumOperator,
    BinaryOperator,UnaryOperator
)


def valid_input(expression: str, operators: dict[str, type[Operator]], symbol) -> None:
    for char in expression:
        if char not in operators and char not in symbol and (not char.isdigit()):
            raise ValueError(f"Invalid character: {char}")