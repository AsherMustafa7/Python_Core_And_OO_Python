# Employee Directory Record

## Problem Overview

An HR directory displays employees in user-friendly lists (`__str__`) and unambiguous developer debug logs (`__repr__`).

## Requirements

- `Employee(emp_id: int, name: str, dept: str, salary: int)`
- `__str__` returns `"Asha (101) - Engineering"`.
- `__repr__` returns `"Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)"`.

## Sample Run

```powershell
uv run python features\t07-oo-python-class-and-object\t07-p02-employee-directory-record\employee_directory.py
```

```text
Asha (101) - Engineering
Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
```

## Code Quality Checks

```powershell
uv run ruff check features\t07-oo-python-class-and-object\t07-p02-employee-directory-record
uv run mypy features\t07-oo-python-class-and-object\t07-p02-employee-directory-record\employee_directory.py
```

## Industry Relevance

Clear `__repr__` implementations save hours of debugging time when inspecting logs and collections.
