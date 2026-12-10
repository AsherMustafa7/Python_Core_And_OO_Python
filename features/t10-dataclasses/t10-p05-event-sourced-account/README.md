# Event-Sourced Account with Typed Events

## Problem Overview

A bank stores immutable, slotted, keyword-only events (`Deposited`, `Withdrawn`), serializes/deserializes them via a type registry (`to_dict` / `from_dict`), and derives account balances by replaying the event log (`replay`).

## Sample Run

```powershell
uv run python features\t10-dataclasses\t10-p05-event-sourced-account\event_sourced_account.py
```

```text
300
[{'type': 'Deposited', 'account_id': 'A1', 'amount': 500}, {'type': 'Withdrawn', 'account_id': 'A1', 'amount': 200}]
```

## Code Quality Checks

```powershell
uv run ruff check features\t10-dataclasses\t10-p05-event-sourced-account
uv run mypy features\t10-dataclasses\t10-p05-event-sourced-account\event_sourced_account.py
```

## Industry Relevance

Event sourcing with `frozen=True, slots=True, kw_only=True` provides a full audit trail and memory-efficient domain events in financial systems.
