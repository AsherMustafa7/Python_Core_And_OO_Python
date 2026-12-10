# New Developer Onboarding Environment

## Problem Overview

Installing packages globally causes version conflicts between projects on the same machine. Every Python project should have its own isolated `.venv` virtual environment.

The objective is to create a virtual environment, activate it, install `requests`, and prove you are using the virtual environment's interpreter rather than the system Python.

## Steps (Windows PowerShell)

```powershell
# 1. Create a virtual environment (never commit .venv to Git!)
python -m venv .venv

# 2. Activate it
.\.venv\Scripts\Activate.ps1

# 3. Install requests inside the virtual environment
pip install requests

# 4. Prove we are using the venv interpreter
where.exe python
pip list
```

### Sample Output

```text
D:\...\project\.venv\Scripts\python.exe
Package            Version
------------------ -------
certifi            2025.x
charset-normalizer 3.x
idna               3.x
pip                24.x
requests           2.x
urllib3            2.x
```

## Verification Script

You can also run `check_env.py` from the repository root to verify `sys.executable` and `sys.prefix != sys.base_prefix`:

```powershell
uv run python features\t06-virtual-environments-and-pip\t06-p01-new-developer-onboarding-environment\check_env.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t06-virtual-environments-and-pip\t06-p01-new-developer-onboarding-environment
uv run mypy features\t06-virtual-environments-and-pip\t06-p01-new-developer-onboarding-environment\check_env.py
```

## Industry Relevance

Per-project virtual environments are the first habit of every professional Python developer so dependencies from one project never break another.
