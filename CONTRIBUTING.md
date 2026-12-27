# Contributing to Calculator CLI

Contributions, bug reports, suggestions, and improvements are welcome.

## Prerequisites

- Python 3.8 or newer.
- Git.
- A GitHub account.

Verify Python:

```bash
python --version
```

On some systems, use `python3` instead of `python`.

## Get started

```bash
git clone https://github.com/Shivam-044/calculator-cli.git
cd calculator-cli
python main.py
```

No third-party Python packages are required.

## Run tests

Before submitting a change, run:

```bash
python -m unittest discover -s tests -v
```

Add tests for new behavior and keep the test suite independent of network access or external services.

## Contribution workflow

1. Fork the repository or obtain collaborator access.
2. Create a focused branch:

   ```bash
   git checkout -b feature/your-feature-name
   ```

3. Make your changes and run the test suite.
4. Commit with a meaningful message:

   ```bash
   git add .
   git commit -m "Add: describe your change"
   ```

5. Push the branch and open a pull request describing the change and its tests.

## Bug reports

Include the steps to reproduce, expected behavior, actual behavior, Python version, and operating system.

Keep changes focused, use readable names, and avoid committing virtual environments, cache files, or generated output.
