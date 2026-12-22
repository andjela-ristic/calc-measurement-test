import argparse
from collections.abc import Sequence


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    return a / b


def modulo(a: float, b: float) -> float:
    """Return the remainder of a / b; its sign follows b."""
    return a % b


OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "modulo": modulo,
}


def parse_number(text: str) -> float:
    """Keep whole numbers as int so large values stay exact."""
    try:
        return int(text)
    except ValueError:
        return float(text)


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="calc", description="Simple calculator")
    parser.add_argument("operation", choices=OPERATIONS)
    parser.add_argument("a", type=parse_number)
    parser.add_argument("b", type=parse_number)
    args = parser.parse_args(argv)
    try:
        print(OPERATIONS[args.operation](args.a, args.b))
    except ZeroDivisionError:
        parser.error("cannot divide by zero")


if __name__ == "__main__":
    main()
