import pytest

import exceptions
from operators import (
    AddOperator,
    AvgOperator,
    DivideOperator,
    FactorialOperator,
    MaxOperator,
    MinOperator,
    MinusSignOperator,
    ModuloOperator,
    MultiplyOperator,
    PowerOperator,
    SubOperator,
    SumOperator,
    TildaOperator,
    UnaryMinusOperator,
)
from tokens_operands import Operand


@pytest.mark.parametrize(
    ("cls", "left", "right", "expected"),
    [
        (AddOperator, 2.0, 3.0, 5.0),
        (SubOperator, 10.0, 4.0, 6.0),
        (MultiplyOperator, 3.0, 4.0, 12.0),
        (DivideOperator, 15.0, 3.0, 5.0),
        (ModuloOperator, 10.0, 3.0, 1.0),
        (PowerOperator, 2.0, 4.0, 16.0),
        (MaxOperator, 3.0, 7.0, 7.0),
        (MinOperator, 3.0, 7.0, 3.0),
        (AvgOperator, 4.0, 10.0, 7.0),
    ],
)
def test_binary_operators_basic(cls, left, right, expected):
    op = cls(Operand(left), Operand(right))
    assert op.evaluate() == pytest.approx(expected)


@pytest.mark.parametrize(
    ("cls", "value", "expected"),
    [
        (UnaryMinusOperator, 5.0, -5.0),
        (MinusSignOperator, 5.0, -5.0),
        (TildaOperator, 5.0, -5.0),
        (FactorialOperator, 5.0, 120.0),
        (FactorialOperator, 0.0, 1.0),
        (SumOperator, 99.0, 9.0),
        (SumOperator, 0.0, 0.0),
    ],
)
def test_unary_operators_basic(cls, value, expected):
    op = cls(Operand(value))
    assert op.evaluate() == pytest.approx(expected)


def test_divide_and_modulo_by_zero():
    with pytest.raises(exceptions.EvaluationError):
        DivideOperator(Operand(5.0), Operand(0.0)).evaluate()
    with pytest.raises(exceptions.EvaluationError):
        ModuloOperator(Operand(5.0), Operand(0.0)).evaluate()


def test_factorial_edge_cases():
    result = FactorialOperator(Operand(150.0)).evaluate()
    assert result > 0
    assert result != float("inf")
    assert isinstance(result, (int, float))

    with pytest.raises(exceptions.EvaluationError):
        FactorialOperator(Operand(-1.0)).evaluate()
    with pytest.raises(exceptions.EvaluationError):
        FactorialOperator(Operand(2.5)).evaluate()
    with pytest.raises(exceptions.EvaluationError):
        FactorialOperator(Operand(151.0)).evaluate()


def test_power_guardrails():
    assert PowerOperator(Operand(2.0), Operand(100.0)).evaluate() == pytest.approx(
        2.0**100.0
    )
    with pytest.raises(exceptions.EvaluationError):
        PowerOperator(Operand(2.0), Operand(101.0)).evaluate()
    with pytest.raises(exceptions.EvaluationError):
        PowerOperator(Operand(0.0), Operand(-1.0)).evaluate()
    with pytest.raises(exceptions.EvaluationError):
        PowerOperator(Operand(10.0), Operand(400.0)).evaluate()


def test_sum_operator_negative_raises():
    with pytest.raises(exceptions.EvaluationError):
        SumOperator(Operand(-4.0)).evaluate()
