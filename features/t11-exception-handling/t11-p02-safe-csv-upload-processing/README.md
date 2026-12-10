# Safe CSV Upload Processing with Clean-up

## Problem Overview

Finance uploads payment CSVs where a single bad row must be recorded without aborting valid rows, and the file handle + temporary `.lock` file must always be cleaned up via `with` and `try / finally`.

## Sample Run

```powershell
uv run python features\t11-exception-handling\t11-p02-safe-csv-upload-processing\csv_upload.py
```

```text
{'processed': 2, 'failed': [(3, 'invalid amount: abc')], 'total': 400}
```

## Code Quality Checks

```powershell
uv run ruff check features\t11-exception-handling\t11-p02-safe-csv-upload-processing
uv run mypy features\t11-exception-handling\t11-p02-safe-csv-upload-processing\csv_upload.py
```

## Industry Relevance

Partial-failure collection and guaranteed cleanup (`with` + `try/finally`) are essential in batch file processors and ETL pipelines.
