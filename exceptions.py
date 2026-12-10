class CalculatorError(Exception):
    """Base exception for all Omega Calculator errors."""


class SyntaxError(CalculatorError):
    """Raised when the expression structure or token sequence is invalid."""


class EvaluationError(CalculatorError):
    """Raised when an operation receives a value outside its valid range."""