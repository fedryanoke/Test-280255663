# TDD Worksheet – Calculator Case (Python)

This worksheet guides you through applying **Test-Driven Development (TDD)** to build a simple calculator in Python using the **Red-Green-Refactor** cycle.

## Case Description

Build a `Calculator` module that supports:
- Addition (`add`)
- Subtraction (`subtract`)
- Multiplication (`multiply`)
- Division (`divide`)

All operations must be **covered by test cases first**, before implementation.

## Project Structure

```
tdd_calculator/
├── calculator/
│   └── operations.py
├── tests/
│   └── test_operations.py
└── README.md
```

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## TDD Cycle Overview

1. **RED Phase** - Write failing tests first
2. **GREEN Phase** - Implement minimum code to pass tests
3. **REFACTOR Phase** - Improve code quality while keeping tests passing

## Test Cases Included

✅ **Addition (5 tests)**
- Positive numbers: 2 + 3 = 5
- Negative numbers: -1 + 1 = 0
- Zero: 0 + 0 = 0
- Mixed signs: -5 + 3 = -2
- Large numbers: 100 + 200 = 300

✅ **Subtraction (5 tests)**
- Basic: 5 - 3 = 2
- Negative result: 0 - 5 = -5
- Negatives: -1 - (-1) = 0
- Zero difference: 10 - 10 = 0
- Mixed: -10 - 5 = -15

✅ **Multiplication (5 tests)**
- Basic: 3 × 4 = 12
- Negative: -2 × 5 = -10
- Zero: 0 × 100 = 0
- Identity: 1 × 42 = 42
- Negatives: -3 × -4 = 12

✅ **Division (6 tests)**
- Basic: 10 ÷ 2 = 5
- Float result: 7 ÷ 2 = 3.5
- Negative: -10 ÷ 2 = -5
- One: 42 ÷ 1 = 42
- Negatives: -10 ÷ -2 = 5
- **Division by zero → ValueError** ⚠️

## Files in This Project

- **`tests/test_operations.py`** - Complete test suite with all assertions
- **`calculator/operations.py`** - Implementation of all 4 operations
- **`README.md`** - This documentation
