class CalculatorError(Exception):
    """Base exception for all potential Calculator errors."""


class EvaluationError(CalculatorError):
    """Raised when an operation receives a value outside its valid range."""
