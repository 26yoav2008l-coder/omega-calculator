from abc import ABC, abstractmethod


class Token(ABC):
    """Base abstract token in the expression pipeline."""

    @abstractmethod
    def evaluate(self) -> float:
        """Return the evaluated numeric value or result for this token."""


class Operand(Token):
    """Token representing an operand."""

    def __init__(self, value: float):
        self.value = value

    def evaluate(self) -> float:
        return float(self.value)
