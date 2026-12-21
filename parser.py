from validation import *
from exceptions import EvaluationError
from operators import (
    Operator,
    AddOperator,
    AvgOperator,
    DivideOperator,
    MaxOperator,
    MinOperator,
    ModuloOperator,
    MultiplyOperator,
    PowerOperator,
    SubOperator,
    UnaryMinusOperator,
    FactorialOperator,
    MinusSignOperator,
    TildaOperator,
    SumOperator,
    BinaryOperator,UnaryOperator
)

def main() -> None:
    expression = input("Enter an expression to calculate: ")
    while 'END' not in expression:
        try:
            result = parse(expression)
            print(result)
        except (ValueError, SyntaxError, ZeroDivisionError, TypeError, EvaluationError) as e:
            print(f"Invalid expression: {e}")
        finally:
            print('enter another expression, or "END" to end run')
            expression = input("Enter an expression to calculate: ")

def set_valid_to_use_operators()-> dict[str, type[Operator]]:
    operators = {
        "+": AddOperator,
        "-": SubOperator,
        "*": MultiplyOperator,
        "/": DivideOperator,
        "^": PowerOperator,
        "%": ModuloOperator,
        "$": MaxOperator,
        "&": MinOperator,
        "@": AvgOperator,
        "!": FactorialOperator,
        "~": TildaOperator,
        "#": SumOperator,
    }
    return operators
def set_valid_to_use_symbols()-> list[str]:
    symbols = ['(', ')', '.', ' ', '\t']
    return symbols

def remove_unwanted_characters(expression: list[str]) -> list[str]:
    return [token for token in expression if token not in (" ", "\t")]

def parse(expression: str) -> float:
    operators: dict[str, type[Operator]] = set_valid_to_use_operators()
    symbols: list[str] = set_valid_to_use_symbols()
    valid_characters(expression, operators, symbols)
    expression = list(expression)
    expression = convert_char_to_tokens(expression)
    expression = remove_unwanted_characters(expression)
    valid_input(expression)
    generate_new_minus_signs(operators)
    while '(' in expression:
        index_open, index_close = find_sub_expression(expression.copy())
        sub_result = convert_sub_to_one_operand(expression[index_open + 1 : index_close], operators)
        del expression[index_open: index_close + 1]
        expression.insert(index_open, sub_result)
    if not '(' in expression and not ')' in expression:
        return convert_sub_to_one_operand(expression, operators).evaluate()
    raise SyntaxError(f"SyntaxError: not matching parentheses")

def find_sub_expression(expression: list) -> tuple[int, int]:
    if '(' in expression and not ')' in expression:
        raise SyntaxError("SyntaxError: not matching parentheses")
    elif '(' not in expression and ')' in expression:
        raise SyntaxError("SyntaxError: not matching parentheses")
    else:
        index_close = expression.index(')')
        expression = expression[:index_close]
        if '(' not in expression:
            raise SyntaxError("SyntaxError: not matching parentheses")
        expression = expression[::-1]
        index_open = index_close - 1 - expression.index("(")
        return index_open, index_close


def convert_sub_to_one_operand(expression: list, operators: dict[str, type[Operator]]) -> Token:
    if len(expression) == 0:
        raise SyntaxError("SyntaxError: no expression between parentheses")
    expression = treat_unary_minus(expression, operators)
    expression = treat_sign_minus(expression, operators)
    valid_operator_sequence(expression, operators)
    operators_in_expression = arrange_operators(expression, operators)
    length = len(operators_in_expression)
    for _ in range(length):
        op_symbol = operators_in_expression.pop(0)
        op_class = operators[op_symbol]
        index_operator = expression.index(op_symbol)
        if issubclass(op_class, BinaryOperator):
            token_1: Token = expression[index_operator - 1]
            token_2:Token = expression[index_operator + 1]
            new_token = op_class(token_1,token_2)
            del expression[index_operator - 1 : index_operator + 2]
            expression.insert(index_operator - 1, new_token)
        else:
            unary_cls: type[UnaryOperator] = op_class
            if unary_cls.get_associativity() == 'left':
                token: Token = expression[index_operator - 1]
                del expression[index_operator - 1 : index_operator + 1]
                expression.insert(index_operator - 1, unary_cls(token))
            else:
                token: Token = expression[index_operator + 1]
                del expression[index_operator : index_operator + 2]
                expression.insert(index_operator , unary_cls(token))
    if len(expression) > 1:
        raise SyntaxError(f"SyntaxError: operands with no operator between them")
    return Operand(expression[0].evaluate())

def arrange_operators(expression: list, operators: dict[str, type[Operator]]) -> list[str]:
    operators_in_expression = []
    count = 0
    for char in expression:
        if char in operators.keys():
            count += 1
    while len(operators_in_expression) < count:
        max_level = 1
        for op in operators.keys():
            if op in expression and operators[op].get_level() > max_level:
                max_level = operators[op].get_level()
        new_expression = expression.copy()
        for char in expression:
            if char in operators.keys() and operators[char].get_level() == max_level:
                operators_in_expression.append(char)
                new_expression.pop(new_expression.index(char))
        expression = new_expression.copy()
    return operators_in_expression

def generate_new_minus_signs(operators: dict[str, type[Operator]]) -> dict[str, type[Operator]]:
    candidates = ("§", "¤", "¶", "¦", "±", "¬", "°")
    used = set(operators.keys())
    selected = [ch for ch in candidates if ch not in used]
    if len(selected) < 2:
        raise RuntimeError("Not enough unused operator symbols available")
    operators[selected[0]] = UnaryMinusOperator
    operators[selected[1]] = MinusSignOperator
    return operators

def _resolve_operator_key(operator_cls: type, operators: dict[str, type[Operator]]) -> str:
    for key, cls in operators.items():
        if cls is operator_cls:
            return key
    raise KeyError(f"Operator class {operator_cls.__name__} is not registered in OPERATORS")

def treat_unary_minus(expression: list, operators: dict[str, type[Operator]]) -> list:
    new_sign :str = _resolve_operator_key(UnaryMinusOperator, operators)
    index :int = 0
    if expression[0] == '-' :
        count: int = 0
        while index < len(expression) - 1 and expression[0] == '-':
            count = (count + 1) % 2
            expression = expression[1:]
        if not isinstance(expression[0], Operand):
            raise SyntaxError(f"SyntaxError: Unary minus must be tied to Operand only")
        if count == 1:
            expression.insert(0, new_sign)
    return expression

def treat_sign_minus(expression: list, operators: dict[str,type[Operator]]) -> list:
    new_sign :str = _resolve_operator_key(MinusSignOperator, operators)
    i :int = 0
    while i < (len(expression) - 1):
        if expression[i] in operators.keys():
            count: int = 0
            while i + 1 + count < len(expression) and expression[i + 1 + count] == '-':
                count += 1
            if count>0:
                if i + 1 + count > len(expression) - 1 or not isinstance(expression[i + 1 + count],Operand):
                    raise SyntaxError(f"Syntax error: minus sign must be tied to Operand only")
                del expression[i + 1 : i + 1 + count]
                if count % 2 == 1:
                    expression.insert(i + 1, new_sign)
                    i += 1
        i += 1
    return expression



def convert_char_to_tokens(expression: list[str]) -> list:
    tokens = []
    num_str = ""
    for char in expression:
        if char.isdigit() or char == ".":
            num_str += char
        else:
            if num_str:
                tokens.append(Operand(float(num_str)))
                num_str = ""
            tokens.append(char)

    if num_str:
        valid_num(num_str)
        tokens.append(Operand(float(num_str)))
    return tokens


if __name__ == "__main__":
    main()