# Payroll for Engineers and Managers

## Problem Overview

Payroll computes monthly pay differently for engineers (performance bonus percentage) and managers (Rs. 2,000 allowance per direct report), while sharing common `Employee` attributes.

## Sample Run

```powershell
uv run python features\t08-inheritance\t08-p02-payroll-for-engineers-and-managers\payroll.py
```

```text
88000.0
110000
```

## Code Quality Checks

```powershell
uv run ruff check features\t08-inheritance\t08-p02-payroll-for-engineers-and-managers
uv run mypy features\t08-inheritance\t08-p02-payroll-for-engineers-and-managers\payroll.py
```

## Industry Relevance

Using `super().__init__` and extending `super().monthly_pay()` avoids code duplication across employee roles.
