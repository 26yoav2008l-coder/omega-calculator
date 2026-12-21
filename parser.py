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
    """set the representative signs for each operator class"""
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
    """set valid char signs in expression other than operators and digits"""
    symbols = ['(', ')', '.', ' ', '\t']
    return symbols

def remove_unwanted_characters(expression: list[str]) -> list[str]:
    """Return a copy of expression with spaces and tabs removed."""
    return [token for token in expression if token not in (" ", "\t")]

def parse(expression: str) -> float:
    """Parse and evaluate a mathematical expression string into a float.

        Order:
            1. Load allowed operators and symbols, then validate all characters.
            2. Convert characters to tokens, strip spaces/tabs, and run initial
               input validation.
            3. Register dynamic symbols for unary and post-operator minus signs.
            4. by order locate the most inner parentheses pair, fold its contents
               with convert_sub_to_one_operand, and replace the sub expression with
               the resulting Operand.
            5. Verify no unmatched parentheses remain, then evaluate and return
               the final expression.

        Raises:
            ValueError: If an unsupported character or malformed number is found.
            SyntaxError: If parentheses are unmatched, a subexpression is empty,
            or operator/operand sequencing is invalid.
            RuntimeError: If no unused symbols remain for dynamic minus signs.
            exceptions.EvaluationError: If evaluating an operator fails for
            example, division by zero.
        """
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
    """Return (open_index, close_index) for the innermost balanced parentheses pair.

        Raises:
            SyntaxError: If parentheses are missing, unmatched, or out of order.
        """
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
    """Fold a flat token list into a single evaluated Operand.

        Order:
            1. Reject an empty token list.
            2. Fold leading unary '-' and post-operator sign-minus chains via treat_unary_minus and treat_sign_minus.
            3. Validate operator placement and neighbor rules with valid_operator_sequence.
            4. Order operator symbols by descending precedence via
               arrange_operators, then by order replace each operator and
               its operand in with a fitting BinaryOperator or UnaryOperator Tokens.
            5. Verify a single root token remains and return Operand(root.evaluate()).

        Raises:
            SyntaxError: If the sub-expression is empty, violates operator sequence
                rules, or leaves multiple unjoined operands.
            exceptions.EvaluationError: If evaluating the resulting operator tree
                fails ,for example, division by zero.
        """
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
    """Return operator symbols ordered by descending precedence, then left-to-right."""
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
    """Assign two unused symbols to UnaryMinusOperator and MinusSignOperator.

        Mutates and returns operators in place.

        Raises:
            RuntimeError: If fewer than two candidate symbols are unused.
        """
    candidates = ("§", "¤", "¶", "¦", "±", "¬", "°")
    used = set(operators.keys())
    selected = [ch for ch in candidates if ch not in used]
    if len(selected) < 2:
        raise RuntimeError("Not enough unused operator symbols available")
    operators[selected[0]] = UnaryMinusOperator
    operators[selected[1]] = MinusSignOperator
    return operators

def _resolve_operator_key(operator_cls: type, operators: dict[str, type[Operator]]) -> str:
    """ After adding unused symbols, finds the new representation symbol

        Raises:
            KeyError: if the symbol was not found in operators.
    """
    for key, cls in operators.items():
        if cls is operator_cls:
            return key
    raise KeyError(f"Operator class {operator_cls.__name__} is not registered in OPERATORS")

def treat_unary_minus(expression: list, operators: dict[str, type[Operator]]) -> list:
    """Replace an odd chain of UnaryMinusOperator at the start of an expression with UnaryMinusOperator's new symbol.

        Raises:
            SyntaxError: If no Operand immediately follows the leading minus chain.
        """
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
    """Replace an odd chain of SignMinusOperator with SignMinusOperator's new symbol.

        A sign minus is considered as '-' placed to the right of any other operator

        Raises:
            SyntaxError: If no Operand immediately follows the leading sign minus chain.
        """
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
    """Converts groups of char digits to an Operand"""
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