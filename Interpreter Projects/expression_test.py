from dataclasses import dataclass

@dataclass
class expression_test:
    name: str
    expr: object
    expected: object = None
    expected_error: str = None