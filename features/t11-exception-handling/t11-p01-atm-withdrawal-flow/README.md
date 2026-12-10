# ATM Withdrawal Flow

## Problem Overview

An ATM must handle invalid non-numeric input and insufficient funds gracefully using `try / except / else` without ever crashing.

## Sample Run

```powershell
uv run python features\t11-exception-handling\t11-p01-atm-withdrawal-flow\atm_withdrawal.py
```

```text
Dispensed 500. Balance: 1500
Please enter a valid number
Insufficient funds. Balance: 2000
```

## Code Quality Checks

```powershell
uv run ruff check features\t11-exception-handling\t11-p01-atm-withdrawal-flow
uv run mypy features\t11-exception-handling\t11-p01-atm-withdrawal-flow\atm_withdrawal.py
```

## Industry Relevance

Catching specific exceptions (`ValueError`) instead of bare `except:` keeps user-facing apps safe without hiding unexpected bugs.
