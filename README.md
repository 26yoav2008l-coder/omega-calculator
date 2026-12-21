# Calculator

Python command-line calculator built around an object-oriented operator tree. It tokenizes, validates, and computes mathematical expressions featuring custom unary/binary operators, context-sensitive minus signs, and strict syntax checking.

## Key Capabilities

- **Object-Oriented Operator Hierarchy:** Every operator inherits from `Operator` (`BinaryOperator` or `UnaryOperator`), encapsulating its own precedence level, associativity, and evaluation logic.
- **Context-Aware Minus Disambiguation:** Dynamically maps leading unary minuses and post-operator sign minuses to temporary internal symbols at runtime, separating their precedence from standard subtraction.
- **Iterative Parentheses Folding:** Locates and collapses nested parentheses from the inside out before evaluating the outer expression.
- **Multi-Stage Validation:** Guards against malformed numbers, illegal character sequences, invalid operator adjacency, and math domain errors (such as division by zero or negative factorials).

## Supported Operators

Operators are evaluated from highest precedence to lowest (left-to-right for ties):

| Symbol | Operation | Type | Precedence |
| :---: | :--- | :--- | :---: |
| `-` | Post-operator sign minus | Prefix Unary | 7 |
| `~` | Logical/numeric negation | Prefix Unary | 6 |
| `!` | Factorial (integers `0..150`) | Postfix Unary | 6 |
| `#` | Recursive digit sum | Postfix Unary | 6 |
| `$` | Maximum of two values | Binary | 5 |
| `&` | Minimum of two values | Binary | 5 |
| `@` | Average of two values | Binary | 5 |
| `%` | Modulo | Binary | 4 |
| `^` | Exponentiation | Binary | 3 |
| `-` | Leading unary minus | Prefix Unary | 2.5 |
| `*`, `/` | Multiplication, Division | Binary | 2 |
| `+`, `-` | Addition, Subtraction | Binary | 1 |

## How It Works (Architecture)

1. **Sanitization & Tokenization (`parse`, `convert_char_to_tokens`):**
   Scans the raw string against allowed symbols, strips spaces/tabs, and groups numeric characters into `Operand` objects.
2. **Dynamic Minus Resolution (`generate_new_minus_signs`, `treat_unary_minus`, `treat_sign_minus`):**
   Because `-` serves three distinct roles, the parser deletes consecutive minus chains and substitutes odd chains with unused runtime symbols bound to `UnaryMinusOperator` (level `2.5`) or `MinusSignOperator` (level `7`).
3. **Sub-Expression Reduction (`find_sub_expression`, `convert_sub_to_one_operand`):**
   Extracts the most inner `(...)` slice, validates neighbor adjacency (`valid_operator_sequence`), sorts operators by precedence (`arrange_operators`), and folds tokens into a single evaluated `Operand`.

## Running the Calculator

Requires **Python 3.10** or newer.

```bash
python main.py
```

### Interactive Session Example

```text
Enter an expression to calculate: (2 + 5 * 3) \$ 20
20.0
enter another expression, or "END" to end run
Enter an expression to calculate: ~-4!
24.0
enter another expression, or "END" to end run
Enter an expression to calculate: END
```

## Running Tests

The test suite uses `pytest` to verify operator precedence, edge cases, and custom exceptions (`SyntaxError`, `ValueError`, `EvaluationError`).

```bash
pip install pytest
pytest -v
```
