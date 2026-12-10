# Separating Runtime and Developer Dependencies

## Problem Overview

Shipping linters, type checkers and test runners inside a production Docker image wastes hundreds of megabytes and increases attack surface.

The objective is to declare runtime dependencies (`requests`) separately from developer dependencies (`pytest`, `ruff`, `mypy`) in `pyproject.toml`, showing that `pip install .` and `pip install ".[dev]"` install different sets of packages.

## Steps (Windows PowerShell)

```powershell
cd features\t06-virtual-environments-and-pip\t06-p03-separating-runtime-and-developer-dependencies

# Plain runtime install (pytest is NOT installed -> 0)
pip install .
(pip list --format=freeze | Select-String "pytest").Count

# Developer install (pytest IS installed -> 1)
pip install ".[dev]"
(pip list --format=freeze | Select-String "pytest").Count
```

### Expected Output

```text
0
1
```

## Verification Script

```powershell
uv run python features\t06-virtual-environments-and-pip\t06-p03-separating-runtime-and-developer-dependencies\check_groups.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t06-virtual-environments-and-pip\t06-p03-separating-runtime-and-developer-dependencies
uv run mypy features\t06-virtual-environments-and-pip\t06-p03-separating-runtime-and-developer-dependencies\check_groups.py
```

## Industry Relevance

Keeping production images lean by separating `[project].dependencies` from optional `[project.optional-dependencies].dev` groups speeds up builds, saves storage and reduces security exposure.
