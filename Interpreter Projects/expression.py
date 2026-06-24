from dataclasses import dataclass

class InterpreterError(Exception):
    pass

class expression:
    def type_name(self, value):
        if type(value) is int:
            return "int"
        if type(value) is bool:
            return "bool"
        if type(value) is str:
            return "string"
        if type(value) is list:
            return "list"
        if value is None:
            return "none"
        return type(value).__name__

    def check_int(self, value):
        if type(value) is not int:
            raise InterpreterError(
                f"Type error: expected int, got {self.type_name(value)}"
            )

    def check_bool(self, value):
        if type(value) is not bool:
            raise InterpreterError(
                f"Type error: expected bool, got {self.type_name(value)}"
            )

    def check_list(self, value):
        if type(value) is not list:
            raise InterpreterError(
                f"Type error: expected list, got {self.type_name(value)}"
            )

    def eval(self, expr):
        # Integer literal
        if type(expr) is int:
            return expr

        # Invalid bare string
        # In your interpreter, strings should be written as ["str", "hello"]
        if type(expr) is str:
            raise InterpreterError(
                f"Invalid expression: bare string '{expr}'. "
                f"Use ['str', '{expr}'] for string literals."
            )

        if not isinstance(expr, list):
            raise InterpreterError(f"Invalid expression: {expr}")

        op = expr[0]

        # String literal
        if op == "str":
            return expr[1]

        # Boolean literals
        elif op == "true":
            return True

        elif op == "false":
            return False

        # None literal
        elif op == "none":
            return None

        # List literal
        elif op == "list":
            elements = expr[1]
            result = []

            for element in elements:
                result.append(self.eval(element))

            return result

        # Arithmetic
        elif op in ["+", "-", "*", "/"]:
            left = self.eval(expr[1])
            right = self.eval(expr[2])

            # Allow string + string
            if op == "+" and type(left) is str and type(right) is str:
                return left + right

            self.check_int(left)
            self.check_int(right)

            if op == "+":
                return left + right
            elif op == "-":
                return left - right
            elif op == "*":
                return left * right
            elif op == "/":
                if right == 0:
                    raise InterpreterError("Runtime error: division by zero")
                return left // right

        # Comparisons
        elif op in [">", "<", "=="]:
            left = self.eval(expr[1])
            right = self.eval(expr[2])

            if op == "==":
                return left == right

            self.check_int(left)
            self.check_int(right)

            if op == ">":
                return left > right
            elif op == "<":
                return left < right

        # Boolean operations
        elif op == "and":
            left = self.eval(expr[1])
            right = self.eval(expr[2])

            self.check_bool(left)
            self.check_bool(right)

            return left and right

        elif op == "or":
            left = self.eval(expr[1])
            right = self.eval(expr[2])

            self.check_bool(left)
            self.check_bool(right)

            return left or right

        elif op == "not":
            value = self.eval(expr[1])
            self.check_bool(value)
            return not value

        # List operations
        elif op == "len":
            value = self.eval(expr[1])
            self.check_list(value)
            return len(value)

        elif op == "get":
            value = self.eval(expr[1])
            index = self.eval(expr[2])

            self.check_list(value)
            self.check_int(index)

            if index < 0 or index >= len(value):
                raise InterpreterError("Runtime error: list index out of range")

            return value[index]

        # Type checking
        elif op == "type":
            value = self.eval(expr[1])
            return self.type_name(value)

        else:
            raise InterpreterError(f"Unknown operator: {op}")
interpreter = expression()
if "TestRunner" in globals() and "tests" in globals():
    runner_cls = globals()["TestRunner"]
    runner = runner_cls(interpreter)
    runner.run_all_tests(globals()["tests"])
