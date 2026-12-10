# Reproducible Build for Deployment

## Problem Overview

Apps often work locally but break on production servers because a dependency upgraded to a newer version between installs. Pinning exact versions (`==`) guarantees identical installs everywhere.

The objective is to freeze exact versions into `requirements.txt`, build a brand-new virtual environment from that file, and verify both environments match with zero differences.

## Steps (Windows PowerShell)

```powershell
# 1. Freeze exact installed versions from .venv
pip freeze > requirements.txt

# 2. Create a fresh second environment and install from requirements.txt
python -m venv .venv2
.\.venv2\Scripts\pip install -r requirements.txt

# 3. Compare both environments (empty output means identical!)
Compare-Object (pip freeze) (.\.venv2\Scripts\pip freeze)
```

### Expected Output

```text
(no output from Compare-Object -> environments are identical)
```

## Verification Script

```powershell
uv run python features\t06-virtual-environments-and-pip\t06-p02-reproducible-build-for-deployment\compare_envs.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t06-virtual-environments-and-pip\t06-p02-reproducible-build-for-deployment
uv run mypy features\t06-virtual-environments-and-pip\t06-p02-reproducible-build-for-deployment\compare_envs.py
```

## Industry Relevance

Pinned requirements and lockfiles (`requirements.txt`, `uv.lock`) prevent "works on my machine" failures during deployment.
