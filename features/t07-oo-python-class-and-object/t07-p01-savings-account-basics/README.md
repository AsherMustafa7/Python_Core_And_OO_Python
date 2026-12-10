# Savings Account Basics

## Problem Overview

A retail bank's mobile app needs an `Account` class that tracks an owner's balance and enforces business rules: no negative deposits, no negative withdrawals, and no overdrafts.

## Requirements

- `Account(owner: str, balance: int = 0)`
- `deposit(amount: int)` — adds money; rejects `<= 0` with `ValueError`.
- `withdraw(amount: int)` — subtracts money; rejects `<= 0` or overdrafts with `ValueError`.

## Sample Run

```powershell
uv run python features\t07-oo-python-class-and-object\t07-p01-savings-account-basics\savings_account.py
```

```text
1300
ValueError: Insufficient balance
```

## Code Quality Checks

```powershell
uv run ruff check features\t07-oo-python-class-and-object\t07-p01-savings-account-basics
uv run mypy features\t07-oo-python-class-and-object\t07-p01-savings-account-basics\savings_account.py
```

## Industry Relevance

Encapsulating state and validation rules inside a class guarantees an object can never end up with an invalid balance.
