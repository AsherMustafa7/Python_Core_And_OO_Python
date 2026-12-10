# Signup Form Validators Module

## Problem Overview

Three web apps in a company each wrote their own email and password checks, and each ended up with different bugs. The team decides to put the validation logic into one shared module.

The objective is to create `validators.py` with reusable `is_valid_email` and `is_strong_password` functions, and import them into `signup.py`.

## Requirements

- In `validators.py`:
  - `is_valid_email(text: str) -> bool`
  - `is_strong_password(text: str) -> bool` (at least 8 characters, 1 uppercase letter, 1 digit, and 1 symbol)
- In `signup.py`:
  - Import both functions from `validators`.
  - `signup(email: str, password: str) -> dict[str, object]` returning `{"ok": True/False, "errors": [...]}`.

## Implementation

### Input

```python
signup("asha@x.com", "Passw0rd!")
signup("asha", "abc")
```

### Expected Output

```text
{'ok': True, 'errors': []}
{'ok': False, 'errors': ['invalid_email', 'weak_password']}
```

## Concepts Practised

- **Reusable Modules:** Splitting shared logic into its own `.py` file.
- **Importing Across Files:** Using `from validators import ...`.
- **Single Source of Truth:** Fixing a validation bug once fixes it for every caller.

## Running the Program

From the problem folder:

```powershell
cd features\t05-modules\t05-p01-signup-form-validators-module
uv run python signup.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t05-modules\t05-p01-signup-form-validators-module
uv run mypy features\t05-modules\t05-p01-signup-form-validators-module\validators.py features\t05-modules\t05-p01-signup-form-validators-module\signup.py
```

## Industry Relevance

Every production codebase extracts common validation rules into shared modules so web apps, mobile APIs and background jobs all enforce identical rules.
