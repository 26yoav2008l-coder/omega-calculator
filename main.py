from parser import parse
from exceptions import EvaluationError

def main() -> None:
    expression = input("Enter an expression to calculate: ")
    while "END" not in expression:
        try:
            result = parse(expression)
            print(result)
        except (
            ValueError,
            SyntaxError,
            ZeroDivisionError,
            TypeError,
            EvaluationError,
        ) as e:
            print(f"Invalid expression: {e}")
        finally:
            print('enter another expression, or "END" to end run')
            expression = input("Enter an expression to calculate: ")

if __name__ == "__main__":
    main()