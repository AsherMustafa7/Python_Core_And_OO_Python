# Patient Record with Safe Defaults

## Problem Overview

Using `field(default_factory=list)` gives every `Patient` instance its own separate `allergies` list, preventing the classic mutable-default bug.

## Sample Run

```powershell
uv run python features\t10-dataclasses\t10-p02-patient-record-with-safe-defaults\patient_record.py
```

```text
Patient(name='Asha', age=34, allergies=['penicillin'])
[]
```

## Code Quality Checks

```powershell
uv run ruff check features\t10-dataclasses\t10-p02-patient-record-with-safe-defaults
uv run mypy features\t10-dataclasses\t10-p02-patient-record-with-safe-defaults\patient_record.py
```

## Industry Relevance

Avoiding shared mutable defaults prevents subtle data leaks between records in healthcare, finance and web services.
