# Fixing a Circular Import in a Banking Package

## Problem Overview

After a refactor, `bank.accounts` imported `Transaction` from `bank.transactions`, and `bank.transactions` imported `Account` from `bank.accounts`. When the service started, Python crashed with:

```text
ImportError: cannot import name 'Transaction' from partially initialized module 'bank.transactions'
```

The objective is to fix the circular import in **two different ways** while keeping `mypy` completely green, and explain which fix is better and why.

## The Two Fixes

### Fix (a) — Extract Shared Types (`bank/`)

Move `Account` and `Transaction` into a third module, `bank/types.py`, that imports neither `accounts` nor `transactions`. Both `bank/accounts.py` and `bank/transactions.py` now import from `bank/types.py`.

```text
accounts.py ──▶ types.py ◀── transactions.py
```

### Fix (b) — `typing.TYPE_CHECKING` + String Annotations (`fix_b_type_checking/bank/`)

Keep `Account` in `accounts.py` and `Transaction` in `transactions.py`, but wrap the cross-imports inside `if TYPE_CHECKING:` and quote the type hints (`"Transaction"`, `"Account"`). `mypy` still checks the types, while Python skips those imports at runtime.

## Which Fix Is Preferred and Why?

**Fix (a) — extracting shared types into `bank/types.py` — is preferred.**

- **Fixes the architecture:** It removes the actual circular dependency so imports flow cleanly in one direction (`accounts` / `transactions` → `types`).
- **No runtime surprises:** You can use `Account` and `Transaction` both as type hints and as real runtime classes (for example `isinstance(...)` or creating instances) without hitting `NameError`.
- **When Fix (b) is useful:** `TYPE_CHECKING` is still a handy tool when two classes genuinely only reference each other in type annotations and splitting files would be overkill.

## Implementation

### Input

```powershell
uv run python -c "import bank.accounts; print('OK')"
```

### Expected Output

```text
OK
```

## Concepts Practised

- **Circular Imports:** Why partially initialized modules raise `ImportError`.
- **Dependency Layering:** Putting shared domain types in a lower-level `types.py` module.
- **`typing.TYPE_CHECKING`:** Type-only imports that `mypy` reads and Python skips at runtime.
- **Forward / String Annotations:** Quoting type names like `"Transaction"`.

## Running the Program

From the problem folder:

```powershell
cd features\t05-modules\t05-p05-fixing-a-circular-import-in-a-banking-package

# Test Fix (a) - shared types
uv run python -c "import bank.accounts; print('OK')"

# Test Fix (b) - TYPE_CHECKING
cd fix_b_type_checking
uv run python -c "import bank.accounts; print('OK')"
```

## Code Quality Checks

```powershell
uv run ruff check features\t05-modules\t05-p05-fixing-a-circular-import-in-a-banking-package
uv run mypy features\t05-modules\t05-p05-fixing-a-circular-import-in-a-banking-package\bank
uv run mypy features\t05-modules\t05-p05-fixing-a-circular-import-in-a-banking-package\fix_b_type_checking\bank
```

## Industry Relevance

Circular imports are one of the most common pain points as Python services grow. Keeping dependencies pointing in one direction (clean layering) prevents startup crashes and keeps large codebases easy to test and refactor.
