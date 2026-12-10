from abc import ABC, abstractmethod
import exceptions

from tokens_operands import Token


class Operator(Token,ABC):
    def __init__(self, level):
        super().__init__()
        self.level = level
    @abstractmethod
    def evaluate(self):
        pass


class BinaryOperator(Operator,ABC):
    def __init__(self, left_token: Token, right_token:Token, level:int):
        super().__init__(level)
        self.left_token = left_token
        self.right_token = right_token
    @abstractmethod
    def evaluate(self):
        pass

class UnaryOperator(Operator,ABC):
    def __init__(self, associativity:str, token:Token, level:int):
        super().__init__(level)
        self.token = token
        self.associativity = associativity
    @abstractmethod
    def evaluate(self):
        pass

class AddOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token,level=1)
    def evaluate(self)->float:
        return self.left_token.evaluate() + self.right_token.evaluate()

class SubOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token, level=1)
    def evaluate(self)->float:
        return self.left_token.evaluate() - self.right_token.evaluate()

class MultiplyOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token, level=2)
    def evaluate(self)->float:
        return self.left_token.evaluate() * self.right_token.evaluate()

class DivideOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token, level=2)
    def evaluate(self)->float:
        right = self.right_token.evaluate()
        if right == 0:
            raise exceptions.EvaluationError("Division by zero")
        left = self.left_token.evaluate()
        return left / right

class ModuloOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token, level=4)
    def evaluate(self)->float:
        right = self.right_token.evaluate()
        if right == 0:
            raise exceptions.EvaluationError("Modulo by zero")
        left = self.left_token.evaluate()
        return left % right

class PowerOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token, level=3)
    def evaluate(self)->float:
        return self.left_token.evaluate()**self.right_token.evaluate()

class MaxOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token, level=5)
    def evaluate(self)->float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return left if left > right else right

class MinOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token, level=5)
    def evaluate(self)->float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return left if left < right else right

class AvgOperator(BinaryOperator):
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token, level=5)
    def evaluate(self)->float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return (left + right) / 2

class FactorialOperator(UnaryOperator):
    def __init__(self, token: Token):
        super().__init__('left',token,6)
    def evaluate(self)->float:
        op = self.token.evaluate()
        if op < 0:
            raise exceptions.EvaluationError("Factorial of negative number")
        if op != int(op):
            raise exceptions.EvaluationError("Factorial requires an integer")
        total = 1
        for i in range (1, int(op)+1):
            total = total * i
        return total

class UnaryMinusOperator(UnaryOperator):
    def __init__(self, token: Token):
        super().__init__("right", token, 7)

    def evaluate(self) -> float:
        return -self.token.evaluate()