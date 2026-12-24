# Calculator CLI

A small Python command-line calculator for the four basic arithmetic operations. The arithmetic functions can also be imported and reused without starting the interactive prompt.

## Features

- Addition, subtraction, multiplication, and division.
- Clear errors for division by zero and unsupported operators.
- Input validation for invalid and non-finite numbers.
- No third-party runtime dependencies.
- Unit tests using Python's standard library.

## Requirements

- Python 3.8 or newer.

## Run

Clone the repository and enter the project directory:

```bash
git clone https://github.com/Shivam-044/calculator-cli.git
cd calculator-cli
python main.py
```

Choose an operator and enter two numbers when prompted.

Example:

```text
Select operation: +, -, *, /
Enter operation: *
Enter first number: 6
Enter second number: 3
Result: 18.0
```

## Test

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the same tests on pushes and pull requests targeting `main`.

## Project structure

```text
calculator-cli/
├── .github/
│   └── workflows/
│       └── tests.yml       # Automated test workflow
├── tests/
│   └── test_calculator.py  # Arithmetic and CLI tests
├── main.py                # Calculator functions and CLI entry point
├── README.md
└── CONTRIBUTING.md
```

## Scope

This is an educational CLI project. It does not include a graphical interface, expression parser, calculation history, or scientific functions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup, testing, and contribution guidelines.
