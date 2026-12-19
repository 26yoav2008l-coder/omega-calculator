from abc import ABC, abstractmethod

import exceptions

from tokens_operands import Token


class Operator(Token, ABC):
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
    def __init__(self, left_token: Token, right_token: Token):
        super().__init__()
        self.left_token = left_token
        self.right_token = right_token

    @abstractmethod
    def evaluate(self):
        pass


class UnaryOperator(Operator, ABC):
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
    level = 1

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        return self.left_token.evaluate() + self.right_token.evaluate()


class SubOperator(BinaryOperator):
    level = 1

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        return self.left_token.evaluate() - self.right_token.evaluate()


class MultiplyOperator(BinaryOperator):
    level = 2

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        return self.left_token.evaluate() * self.right_token.evaluate()


class DivideOperator(BinaryOperator):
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
    level = 3

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        return self.left_token.evaluate() ** self.right_token.evaluate()


class MaxOperator(BinaryOperator):
    level = 5

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return left if left > right else right


class MinOperator(BinaryOperator):
    level = 5

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return left if left < right else right


class AvgOperator(BinaryOperator):
    level = 5

    def __init__(self, left_token: Token, right_token: Token):
        super().__init__(left_token, right_token)

    def evaluate(self) -> float:
        left = self.left_token.evaluate()
        right = self.right_token.evaluate()
        return (left + right) / 2


class FactorialOperator(UnaryOperator):
    level = 6

    def __init__(self, token: Token):
        super().__init__("left", token)

    def evaluate(self) -> float:
        op = self.token.evaluate()
        if op < 0:
            raise exceptions.EvaluationError("Factorial of negative number")
        if op != int(op):
            raise exceptions.EvaluationError("Factorial requires an integer")
        total = 1
        for i in range(1, int(op) + 1):
            total = total * i
        return total
    @classmethod
    def get_associativity(cls) -> str:
        return "left"


class UnaryMinusOperator(UnaryOperator):
    level = 2.5

    def __init__(self, token: Token):
        super().__init__("right", token)

    def evaluate(self) -> float:
        return -self.token.evaluate()
    @classmethod
    def get_associativity(cls) -> str:
        return "right"

class MinusSignOperator(UnaryOperator):
    level = 7

    def __init__(self, token: Token):
        super().__init__("right", token)

    def evaluate(self) -> float:
        return -self.token.evaluate()

    @classmethod
    def get_associativity(cls) -> str:
        return "right"

class TildaOperator(UnaryOperator):
    level = 6

    def __init__(self, token: Token):
        super().__init__("right", token)

    def evaluate(self) -> float:
        return -self.token.evaluate()

    @classmethod
    def get_associativity(cls) -> str:
        return "right"

class SumOperator(UnaryOperator):
    level = 6
    def __init__(self, token: Token):
        super().__init__("left", token)
    def evaluate(self) -> float:
        num: float = self.token.evaluate()
        if num < 0 :
            raise exceptions.EvaluationError("SumOperator must get only positive numbers")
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