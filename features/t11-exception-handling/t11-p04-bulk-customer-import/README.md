# Bulk Customer Import with ExceptionGroup

## Problem Overview

A CRM batch importer validates every customer record, collects all errors into a single `ExceptionGroup`, and handles `ValueError` and `KeyError` groups separately using Python 3.11+'s `except*` syntax.

## Sample Run

```powershell
uv run python features\t11-exception-handling\t11-p04-bulk-customer-import\customer_import.py
```

```text
imported ids: [1]
ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
KeyError group: ['id 3: missing age']
```

## Code Quality Checks

```powershell
uv run ruff check features\t11-exception-handling\t11-p04-bulk-customer-import
uv run mypy features\t11-exception-handling\t11-p04-bulk-customer-import\customer_import.py
```

## Industry Relevance

`ExceptionGroup` and `except*` let batch jobs and concurrent workflows report every failure in one pass instead of stopping at the first error.
