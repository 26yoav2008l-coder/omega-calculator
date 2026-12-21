from abc import ABC, abstractmethod

import exceptions
from tokens_operands import Token


class Operator(Token, ABC):
    """Abstract base class for operators.

    Subclasses must implement ``evaluate`` to return float

    Attributes:
    level: Precedence level used to order operator evaluation.
    """

    level: int = 0

    def __init__(self):
        super().__init__()
        self.level = self.__class__.level

    @classmethod
    def get_level(cls) -> int:
        return cls.level

    @abstractmethod
    def evaluate(self):
        pass


class BinaryOperator(Operator, ABC):
    """Abstract base class for binary operators.

    Attributes:
    left, right tokens: the operators evaluate function for them both.
    """

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__()
        self.left_token = left_token
        self.right_token = right_token

    @abstractmethod
    def evaluate(self):
        pass


class UnaryOperator(Operator, ABC):
    """Abstract base class for single-operand operators.

    attr :single token

    associativity: whether the operand appears to left or right"""

    def __init__(self, associativity: str, token: Token):
        super().__init__()
        self.token = token
        self.associativity = associativity

    @classmethod
    def get_associativity(cls) -> str:
        return "left"

    @abstractmethod
    def evaluate(self):
        pass


class AddOperator(BinaryOperator):
    """Binary addition +."""

    level = 1

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        return self.left_token.evaluate() + self.right_token.evaluate()


class SubOperator(BinaryOperator):
    """Binary subtraction. -."""

    level = 1

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        return self.left_token.evaluate() - self.right_token.evaluate()


class MultiplyOperator(BinaryOperator):
    """Binary multiplication *."""

    level = 2

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        return self.left_token.evaluate() * self.right_token.evaluate()


class DivideOperator(BinaryOperator):
    """Binary division operator /.

    Raises: exceptions.EvaluationError: If the right operand evaluates to zero.
    """

    level = 2

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        right = self.right_token.evaluate()
        if right == 0:
            raise exceptions.EvaluationError("Division by zero")
        left = self.left_token.evaluate()
        return left / right


class ModuloOperator(BinaryOperator):
    """Binary modulo %.

    Raises: exceptions.EvaluationError: If the right operand evaluates to zero.
    """

    level = 4

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        right = self.right_token.evaluate()
        if right == 0:
            raise exceptions.EvaluationError("Modulo by zero")
        left = self.left_token.evaluate()
        return left % right


class PowerOperator(BinaryOperator):
    """Binary power ^."""

    level = 3

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        """Raises exceptions.EvaluationError if the exponent is too large."""
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        if abs(left) > 1 and abs(right) > 100:
            raise exceptions.EvaluationError("Power too big to compute")
        if left == 0 and right < 0:
            raise exceptions.EvaluationError(
                "Zero cannot be raised to a negative power"
            )
        try:
            return left**right
        except OverflowError as exc:
            raise exceptions.EvaluationError("Power too big to compute") from exc


class MaxOperator(BinaryOperator):
    """Binary maximum $."""

    level = 5

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return max(right, left)


class MinOperator(BinaryOperator):
    """Binary min &."""

    level = 5

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return min(right, left)


class AvgOperator(BinaryOperator):
    """Binary avg @"""

    level = 5

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return (left + right) / 2


class FactorialOperator(UnaryOperator):
    """Postfix factorial ! for integers."""

    level = 6

    def __init__(self, token: Token):
        super().__init__("left", token)

    def evaluate(self) -> float:
        """Raises exceptions.EvaluationError for negative, noninteger, or >150 values."""
        op = self.token.evaluate()
        if op < 0:
            raise exceptions.EvaluationError("Factorial of negative number")
        if op != int(op):
            raise exceptions.EvaluationError("Factorial requires an integer")
        if op > 150:
            raise exceptions.EvaluationError(
                "Factorial requires operands value less than 150"
            )
        total = 1
        for i in range(1, int(op) + 1):
            total = total * i
        return total

    @classmethod
    def get_associativity(cls) -> str:
        return "left"


class UnaryMinusOperator(UnaryOperator):
    """Leading unary minus -."""

    level = 2.5

    def __init__(self, token: Token):
        super().__init__("right", token)

    def evaluate(self) -> float:
        return -self.token.evaluate()

    @classmethod
    def get_associativity(cls) -> str:
        return "right"


class MinusSignOperator(UnaryOperator):
    """Unary minus after another operator -."""

    level = 7

    def __init__(self, token: Token):
        super().__init__("right", token)

    def evaluate(self) -> float:
        return -self.token.evaluate()

    @classmethod
    def get_associativity(cls) -> str:
        return "right"


class TildaOperator(UnaryOperator):
    """Prefix negative ~."""

    level = 6

    def __init__(self, token: Token):
        super().__init__("right", token)

    def evaluate(self) -> float:
        return -self.token.evaluate()

    @classmethod
    def get_associativity(cls) -> str:
        return "right"


class SumOperator(UnaryOperator):
    """Postfix recursive digit sum #."""

    level = 6

    def __init__(self, token: Token):
        super().__init__("left", token)

    def evaluate(self) -> float:
        """Raises exceptions.EvaluationError for negative values."""
        num: float = self.token.evaluate()
        if num < 0:
            raise exceptions.EvaluationError(
                "SumOperator must get only positive numbers"
            )
        while num > 9:
            representation: str = str(num)
            num = 0
            for char in representation:
                if char.isdigit():
                    num += int(char)
        return num

    @classmethod
    def get_associativity(cls) -> str:
        return "left"
