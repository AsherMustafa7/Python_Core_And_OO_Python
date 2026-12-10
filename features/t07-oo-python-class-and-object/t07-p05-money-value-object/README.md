# Money Value Object for a Billing System

## Problem Overview

A billing platform lost money when amounts in different currencies were added together as plain numbers. An immutable `Money` value object refuses cross-currency arithmetic with `CurrencyMismatchError`.

## Requirements

- `Money(amount: Decimal, currency: str)` (immutable, read-only properties)
- Operator overloading: `__add__`, `__sub__`, `__mul__` (by `int`), `__eq__`, `__lt__`, `__hash__`, `__repr__`
- Raises `CurrencyMismatchError` when combining different currencies
- Hashable so it works in sets and as dict keys

## Sample Run

```powershell
uv run python features\t07-oo-python-class-and-object\t07-p05-money-value-object\money_value_object.py
```

```text
Money(150.50, 'INR')
Money(300.00, 'INR')
[Money(50.50, 'INR'), Money(100.00, 'INR')]
CurrencyMismatchError: cannot add USD to INR
```

## Code Quality Checks

```powershell
uv run ruff check features\t07-oo-python-class-and-object\t07-p05-money-value-object
uv run mypy features\t07-oo-python-class-and-object\t07-p05-money-value-object\money_value_object.py
```

## Industry Relevance

Value objects with operator overloading are a classic Domain-Driven Design pattern that prevents entire categories of financial bugs at the type level.
