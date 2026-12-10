# Resolving a Dependency Conflict

## Problem Overview

Two internal packages require incompatible versions of the same library:
- `legacy-sdk` requires `urllib3<2`
- `modern-sdk` requires `urllib3>=2`

Because Python can only install one version of `urllib3` in an environment, `pip check` flags a broken requirement.

## Reproducing the Conflict

```powershell
cd features\t06-virtual-environments-and-pip\t06-p04-resolving-a-dependency-conflict

# Install modern-sdk first, then force legacy-sdk without re-resolving
pip install ./modern-sdk
pip install ./legacy-sdk
pip check
```

### Sample Output (Conflict)

```text
modern-sdk 1.0.0 has requirement urllib3>=2, but you have urllib3 1.26.20.
```

## Resolving the Conflict

1. Upgrade `legacy-sdk` so it supports `urllib3>=2` (removing the old `<2` cap).
2. Install both packages using `constraints.txt`:

```powershell
pip install -c constraints.txt ./legacy-sdk ./modern-sdk
pip check
```

### Sample Output (Resolved)

```text
No broken requirements found.
```

## Verification Script

```powershell
uv run python features\t06-virtual-environments-and-pip\t06-p04-resolving-a-dependency-conflict\check_conflict.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t06-virtual-environments-and-pip\t06-p04-resolving-a-dependency-conflict
uv run mypy features\t06-virtual-environments-and-pip\t06-p04-resolving-a-dependency-conflict\check_conflict.py
```

## Industry Relevance

Running `pip check` in CI catches broken dependency graphs early, and `constraints.txt` keeps shared libraries aligned across internal SDKs.
