import pytest

from exceptions import EvaluationError
from parser import parse

INVALID_SYNTAX_EXPRESSIONS = [
    # אופרטורים במיקום לא חוקי (Prefix / Postfix / Binary)
    "!5",
    "#123",
    "5$",
    "@10",
    "~",
    "5~",
    # רצף לא חוקי של אופרטורים
    "* / +",
    "~~~5",
    "-~5",
    "--~--5",
    "5 + -~3",
    "5 & * 3",
    "5 + * 2",
    "()",
    "(5 + 3",
    "5 + 3)",
    "((5 + 2)",
    "5 (2 + 3)",
    "(2 + 3) 5",
    "5 5",
    "#",
    "",
    "   ",
]

INVALID_VALUE_EXPRESSIONS = [
    "abc + 1",
    "5 + a",
    "3 ? 4",
    "10 = 10",
    "3.14.5",
    "1.2.3 + 4",
    "..",
]

INVALID_EVALUATION_EXPRESSIONS = [
    "5 / 0",
    "10 / (5 - 5)",
    "5 % 0",
    "0 ^ -2",
    "2 ^ 101",
    "(-5)!",
    "3.5!",
    "151!",
    "(-123)#",
]


@pytest.mark.parametrize("expr", INVALID_SYNTAX_EXPRESSIONS)
def test_invalid_syntax_expressions(expr):
    with pytest.raises(SyntaxError):
        parse(expr)


@pytest.mark.parametrize("expr", INVALID_VALUE_EXPRESSIONS)
def test_invalid_value_expressions(expr):
    with pytest.raises(ValueError):
        parse(expr)


@pytest.mark.parametrize("expr", INVALID_EVALUATION_EXPRESSIONS)
def test_invalid_evaluation_expressions(expr):
    with pytest.raises(EvaluationError):
        parse(expr)
