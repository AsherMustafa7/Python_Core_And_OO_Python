# Report Exporters Using ABC and a Factory

## Problem Overview

A reporting service exports rows as CSV, JSON, or HTML using an abstract `Exporter(ABC)` base class and a `get_exporter(extension)` factory function.

## Sample Run

```powershell
uv run python features\t09-polymorphism\t09-p03-report-exporters\report_exporters.py
```

```text
id,name
1,Asha
2,Ravi
[{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
UnsupportedFormatError: 'pdf' is not supported. Use: csv, json, html
```

## Code Quality Checks

```powershell
uv run ruff check features\t09-polymorphism\t09-p03-report-exporters
uv run mypy features\t09-polymorphism\t09-p03-report-exporters\report_exporters.py
```

## Industry Relevance

Abstract base classes combined with factories make output formats easy to extend without scattering `if/elif` chains across the codebase.
