import ast
import operator


ALLOWED_BINOPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

ALLOWED_UNARYOPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _safe_eval_expr(expr: str) -> float:
    """Safely evaluate a numeric expression with +,-,*,/,//,%,**, parentheses.
    Disallows names, calls, attribute access, etc. Maps caret ^ to ** for convenience.
    """
    # Normalize caret to Python power
    expr = expr.replace("^", "**")

    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.BinOp):
            left = _eval(node.left)
            right = _eval(node.right)
            op_type = type(node.op)
            if op_type not in ALLOWED_BINOPS:
                raise ValueError("Unsupported operator")
            if op_type in (ast.Div, ast.FloorDiv) and right == 0:
                raise ZeroDivisionError("division by zero")
            return ALLOWED_BINOPS[op_type](left, right)
        if isinstance(node, ast.UnaryOp):
            operand = _eval(node.operand)
            op_type = type(node.op)
            if op_type not in ALLOWED_UNARYOPS:
                raise ValueError("Unsupported unary operator")
            return ALLOWED_UNARYOPS[op_type](operand)
        if isinstance(node, ast.Num):  # Py<3.8
            return node.n
        if isinstance(node, ast.Constant):  # Py>=3.8
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError("Only numeric constants are allowed")
        if isinstance(node, ast.Paren):  # not used, kept for clarity
            return _eval(node.value)
        # Explicitly forbid any names, calls, attributes, subscripts, etc.
        raise ValueError("Invalid or unsafe expression")

    parsed = ast.parse(expr, mode="eval")
    return _eval(parsed)


def step_by_step_calculator():
    print("Simple Python Calculator (Step-by-step Mode)")
    print("Operations: +, -, *, /, //, %, ** or ^")
    print("Type 'quit' to exit this mode")

    while True:
        try:
            num1 = input("Enter first number: ")
            if num1.lower() == 'quit':
                break
            num1 = float(num1)

            operation = input("Enter operation (+, -, *, /, //, %, ** or ^): ")
            if operation.lower() == 'quit':
                break
            # Normalize caret
            if operation == '^':
                operation = '**'
            if operation not in ['+', '-', '*', '/', '//', '%', '**']:
                print("Invalid operation. Please try again.")
                continue

            num2 = input("Enter second number: ")
            if num2.lower() == 'quit':
                break
            num2 = float(num2)

            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    print("Error: Division by zero!")
                    continue
                result = num1 / num2
            elif operation == '//':
                if num2 == 0:
                    print("Error: Division by zero!")
                    continue
                result = num1 // num2
            elif operation == '%':
                if num2 == 0:
                    print("Error: Division by zero!")
                    continue
                result = num1 % num2
            elif operation == '**':
                result = num1 ** num2
            else:
                print("Unsupported operation.")
                continue

            print(f"Result: {result}")

        except ValueError:
            print("Invalid input. Please enter numbers only.")


def expression_mode():
    print("Python Calculator (Expression Mode)")
    print("- Enter an expression using numbers, +, -, *, /, //, %, **, ^ and parentheses.")
    print("- Type 'quit' to go back.")
    while True:
        expr = input("expr> ").strip()
        if expr.lower() == 'quit':
            break
        if not expr:
            continue
        try:
            result = _safe_eval_expr(expr)
            print(f"Result: {result}")
        except ZeroDivisionError:
            print("Error: Division by zero!")
        except Exception as e:
            print(f"Invalid expression: {e}")


def calculator():
    while True:
        print("\n=== Python Calculator ===")
        print("1) Step-by-step mode")
        print("2) Expression mode")
        print("q) Quit")
        choice = input("Select an option: ").strip().lower()
        if choice == '1':
            step_by_step_calculator()
        elif choice == '2':
            expression_mode()
        elif choice in ('q', 'quit', 'exit'):
            break
        else:
            print("Invalid selection. Choose 1, 2 or q.")


if __name__ == "__main__":
    calculator()
