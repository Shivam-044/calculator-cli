"""A small, reusable arithmetic calculator with a command-line interface."""

import math
from typing import Callable, Dict


def add(a: float, b: float) -> float:
    return a + b


def sub(a: float, b: float) -> float:
    return a - b


def mul(a: float, b: float) -> float:
    return a * b


def div(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b


OPERATIONS: Dict[str, Callable[[float, float], float]] = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
}


def calculate(a: float, b: float, operator: str) -> float:
    """Calculate a result or raise a clear error for an unsupported operation."""
    try:
        operation = OPERATIONS[operator]
    except KeyError as exc:
        raise ValueError(f"Unsupported operation: {operator!r}") from exc
    return operation(a, b)


def read_number(prompt: str) -> float:
    """Read a finite floating-point number from standard input."""
    raw = input(prompt).strip()
    try:
        value = float(raw)
    except ValueError as exc:
        raise ValueError("Please enter a valid number.") from exc

    if not math.isfinite(value):
        raise ValueError("Please enter a finite number.")
    return value


def main() -> int:
    print("Select operation: +, -, *, /")
    operator = input("Enter operation: ").strip()

    if operator not in OPERATIONS:
        print("Invalid operation. Choose one of: +, -, *, /.")
        return 1

    try:
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        result = calculate(a, b, operator)
    except (ValueError, ZeroDivisionError) as exc:
        print(f"Error: {exc}")
        return 1

    print(f"Result: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
