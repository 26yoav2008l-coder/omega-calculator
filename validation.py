from operators import BinaryOperator, Operator, TildaOperator, UnaryOperator
from tokens_operands import *


def valid_characters(
    expression: str, operators: dict[str, type[Operator]], symbol: list
) -> None:
    """Verify every character is an operator, allowed symbol, or digit.

    Raises:
        ValueError: If an unsupported character is encountered.
    """
    for char in expression:
        if char not in operators and char not in symbol and (not char.isdigit()):
            raise ValueError(f"Invalid character: {char}")


def valid_input(expression: list[str]) -> None:
    """Run non-operator token validations on a tokenized expression."""
    valid_num_sequence(expression)


def valid_num_sequence(expression: list) -> None:
    """Ensure operands are separated by operators or parentheses.

    Raises:
        SyntaxError: If adjacent operands or missing operators are found.
    """
    index: int = 0
    while index < len(expression) - 1:
        if isinstance(expression[index], Operand):
            if (
                isinstance(expression[index + 1], Operand)
                or expression[index + 1] == "("
            ):
                raise SyntaxError(
                    f"between two operands there must be an operator: {expression[index]}"
                )
            if index > 0 and (
                isinstance(expression[index - 1], Operand)
                or expression[index - 1] == ")"
            ):
                raise SyntaxError(
                    f"between two operands there must be an operator: {expression[index]}"
                )
        index += 1


def valid_operator_sequence(
    expression: list[str], operators: dict[str, type[Operator]]
) -> None:
    """Validate operand presence and neighbor rules for all operators.

    Raises:
        SyntaxError: If the expression lacks operands or violates operator rules.
    """
    empty_check(expression)
    index: int = 0
    while index < len(expression):
        char = expression[index]
        if char in operators:
            if issubclass(operators[char], BinaryOperator):
                check_binary_neighbors(expression, operators, index)
            else:
                check_unary_neighbors(expression, operators, index)
        index += 1


def empty_check(expression: list) -> None:
    """Ensure at least one operand exists in the expression.

    Raises:
        SyntaxError: If no Operand tokens are present.
    """
    for char in expression:
        if isinstance(char, Operand):
            return
    raise SyntaxError(f"No operands in expression: {expression}")


def check_binary_neighbors(
    expression: list[str], operators: dict[str, type[Operator]], index: int
) -> None:
    """Validate operand slots and neighbor precedence for a binary operator.

    Checks three rules:
        1. The operator is not at the start or end of expression.
        2. Right neighbor cannot be another binary operator, a left-associative
           unary operator, or a unary operator with lower precedence.
        3. Left neighbor cannot be a right-associative unary operator or a
           unary operator with lower precedence.

    Raises:
        SyntaxError: If any neighbor or operand-count rule is violated.
    """
    if index == 0 or index == len(expression) - 1:
        raise SyntaxError(
            f"binary operator must receive two operands: {expression[index]}"
        )
    char_before = expression[index - 1]
    char_after = expression[index + 1]
    if char_after in operators:
        if not issubclass(operators[char_after], UnaryOperator):
            raise SyntaxError(
                f"binary operator {expression[index]} cannot be placed before another binary operator : {char_after} "
            )
        unary_cls: type[UnaryOperator] = operators[char_after]
        if (
            unary_cls.get_associativity() == "left"
            or unary_cls.get_level() < operators[expression[index]].get_level()
        ):
            raise SyntaxError(
                f"binary operator {expression[index]} cannot be placed before unary operator : {char_after} "
            )

    if char_before in operators and issubclass(operators[char_before], UnaryOperator):
        unary_cls: type[UnaryOperator] = operators[char_before]
        if (
            unary_cls.get_associativity() == "right"
            or unary_cls.get_level() < operators[expression[index]].get_level()
        ):
            raise SyntaxError(
                f"binary operator {expression[index]} cannot be placed after unary operator : {char_before} "
            )


def one_tilde_only(
    expression: list[str], operators: dict[str, type[Operator]], index: int
) -> None:
    """Ensure TildaOperator does not repeat before its operand.

    Raises:
        SyntaxError: If multiple tildas appear or no operand follows.
    """
    count: int = 1
    while index + count < len(expression) and not isinstance(
        expression[index + count], Operand
    ):
        if issubclass(operators[expression[index + count]], TildaOperator):
            raise SyntaxError("there cannot appear more than one tilda operator") # noqa: TRY004
        count += 1
    if count + index == len(expression):
        raise SyntaxError(f"operator {expression[index]} must be assigned an operand")


def check_unary_neighbors(
    expression: list[str], operators: dict[str, type[Operator]], index: int
) -> None:
    """Validate operand placement and chaining rules for a unary operator.

    Checks three rules:
        1. checks one_tilde_only.
        2. Verifies a neighbor token exists on the side matching its
           associativity (right for prefix, left for postfix).
        3. If the neighbor is unary, enforces matching associativity and
           valid precedence ordering.

    Raises:
        SyntaxError: If an operand is missing or chained unary operators conflict.
    """
    if issubclass(operators[expression[index]], TildaOperator):
        one_tilde_only(expression, operators, index)

    unary_cls: type[UnaryOperator] = operators[expression[index]]
    if unary_cls.get_associativity() == "right":
        if index == len(expression) - 1:
            raise SyntaxError(
                f"operator {expression[index]} must be assigned an operand"
            )
        char = expression[index + 1]
    else:
        if index == 0:
            raise SyntaxError(
                f"operator {expression[index]} must be assigned an operand"
            )
        char = expression[index - 1]

    if char in operators and issubclass(operators[char], UnaryOperator):
        unary_cls_neighbor: type[UnaryOperator] = operators[char]
        if unary_cls.get_associativity() != unary_cls_neighbor.get_associativity():
            raise SyntaxError(
                f"unary operators {expression[index]} and {char} must hold same associativity"
            )
        if unary_cls.get_level() > unary_cls_neighbor.get_level():
            raise SyntaxError(
                f"the two unary operators: {expression[index]} and {char} are placed in the wrong order"
            )


def valid_num(num: str) -> None:
    """Ensure a numeric string contains at most one decimal point.

    Raises:
        ValueError: If more than one ``'.'`` is present.
    """
    count = 0
    for char in num:
        if char == ".":
            count += 1
    if count > 1:
        raise ValueError(f"Invalid number: {num}")
