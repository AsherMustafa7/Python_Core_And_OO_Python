# Parking Lot Management

## Problem Overview

A mall parking system issues increasing ticket IDs starting from `1`, tracks free slots via a read-only `available_slots` property, and charges Rs. 30 per hour when a car leaves.

## Requirements

- `ParkingLot(capacity: int)`
- `park(plate: str) -> int` — raises `LotFullError` when full.
- `leave(ticket_id: int, hours: int) -> int` — raises `InvalidTicketError` for unknown ticket IDs.
- Read-only `@property available_slots -> int`.

## Sample Run

```powershell
uv run python features\t07-oo-python-class-and-object\t07-p04-parking-lot-management\parking_lot.py
```

```text
1
2
LotFullError: No free slots
90
1
```

## Code Quality Checks

```powershell
uv run ruff check features\t07-oo-python-class-and-object\t07-p04-parking-lot-management
uv run mypy features\t07-oo-python-class-and-object\t07-p04-parking-lot-management\parking_lot.py
```

## Industry Relevance

Stateful objects with custom domain exceptions (`LotFullError`, `InvalidTicketError`) and encapsulated internal state prevent callers from corrupting inventory or slot counts.
