from dataclasses import dataclass
from expression import InterpreterError, expression

@dataclass
class ExpressionTest:
    name: str
    expr: object
    expected: object = None
    expected_error: str = None


def expression_test(name, expr, expected=None, expected_error=None):
    return ExpressionTest(
        name=name,
        expr=expr,
        expected=expected,
        expected_error=expected_error,
    )


class TestRunner:
    def __init__(self, interpreter):
        self.interpreter = interpreter

    def run_one_test(self, test):
        try:
            result = self.interpreter.eval(test.expr)

            if test.expected_error is not None:
                print(f"FAILED: {test.name}")
                print(f"  Expected error containing: {test.expected_error}")
                print(f"  But got normal result: {result}")
                return False

            if result == test.expected:
                print(f"PASSED: {test.name}")
                return True
            else:
                print(f"FAILED: {test.name}")
                print(f"  Expected: {test.expected}")
                print(f"  Got:      {result}")
                return False

        except InterpreterError as e:
            error_message = str(e)

            if test.expected_error is not None and test.expected_error in error_message:
                print(f"PASSED: {test.name}")
                return True
            else:
                print(f"FAILED: {test.name}")
                print(f"  Unexpected error: {error_message}")
                return False

    def run_all_tests(self, tests):
        passed = 0

        for test in tests:
            if self.run_one_test(test):
                passed += 1

        print()
        print(f"{passed}/{len(tests)} tests passed")


def load_tests():
    return [
        expression_test(
            name="integer addition",
            expr=["+", 3, 4],
            expected=7
        ),

        expression_test(
            name="nested arithmetic",
            expr=["*", ["+", 2, 3], 4],
            expected=20
        ),

        expression_test(
            name="integer division",
            expr=["/", 10, 2],
            expected=5
        ),

        expression_test(
            name="division by zero",
            expr=["/", 10, 0],
            expected_error="division by zero"
        ),

        expression_test(
            name="string literal",
            expr=["str", "hello"],
            expected="hello"
        ),

        expression_test(
            name="string concatenation",
            expr=["+", ["str", "hello"], ["str", " world"]],
            expected="hello world"
        ),

        expression_test(
            name="int plus string error",
            expr=["+", 3, ["str", "hello"]],
            expected_error="Type error"
        ),

        expression_test(
            name="boolean and",
            expr=["and", ["true"], ["false"]],
            expected=False
        ),

        expression_test(
            name="boolean not",
            expr=["not", ["false"]],
            expected=True
        ),

        expression_test(
            name="boolean type error",
            expr=["and", 1, ["true"]],
            expected_error="expected bool"
        ),

        expression_test(
            name="list length",
            expr=["len", ["list", [1, 2, 3]]],
            expected=3
        ),

        expression_test(
            name="list get",
            expr=["get", ["list", [10, 20, 30]], 1],
            expected=20
        ),

        expression_test(
            name="list index out of range",
            expr=["get", ["list", [10, 20, 30]], 5],
            expected_error="list index out of range"
        ),

        expression_test(
            name="type of integer",
            expr=["type", 5],
            expected="int"
        ),

        expression_test(
            name="type of string",
            expr=["type", ["str", "hello"]],
            expected="string"
        ),

        expression_test(
            name="type of list",
            expr=["type", ["list", [1, 2, 3]]],
            expected="list"
        ),

        expression_test(
            name="unknown operator",
            expr=["power", 2, 3],
            expected_error="Unknown operator"
        )
    ]


if __name__ == "__main__":
    interpreter = expression()
    runner = TestRunner(interpreter)
    runner.run_all_tests(load_tests())
    print(runner)