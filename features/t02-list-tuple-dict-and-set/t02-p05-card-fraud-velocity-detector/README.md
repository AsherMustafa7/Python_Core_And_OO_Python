# Card Fraud Velocity Detector

## Problem Overview

A payments company wants to flag suspicious card activity automatically. A card is flagged when:

| Rule | Condition |
| --- | --- |
| `VELOCITY` | More than 3 transactions within 60 seconds |
| `DEVICE_HOPPING` | 3 or more different devices within 10 minutes (600 seconds) |

The objective is to process transactions in time order using a **dict of deques** (one sliding window per card) and **sets** to count distinct devices, and report the first transaction that breaks each rule.

## Requirements

Implement the following function:

```python
detect_fraud(transactions: list[tuple[str, str, str, int]]) -> list[tuple[str, str]]
```

Each transaction is `(txn_id, card, device, timestamp_seconds)`.

The function should:

- Process transactions in order of their timestamp.
- Keep a separate sliding window for every card.
- Remove old entries from the window when they fall outside the time limit.
- Report a rule only **once per card**, at the first transaction that breaks it.
- Return a list of `(txn_id, rule)` alerts.

## Implementation

### Input

```python
[
    ("T1", "C1", "D1", 0),
    ("T2", "C1", "D1", 10),
    ("T3", "C1", "D1", 20),
    ("T4", "C1", "D1", 30),
    ("T5", "C2", "D1", 35),
    ("T6", "C2", "D2", 100),
    ("T7", "C2", "D3", 200),
]
```

### Expected Output

```text
[('T4', 'VELOCITY'), ('T7', 'DEVICE_HOPPING')]
```

### How the Alerts Are Raised

| Txn | Card | Velocity window (last 60 s) | Devices (last 600 s) | Alert |
| --- | --- | --- | --- | --- |
| T1 | C1 | `[0]` | `{D1}` | – |
| T2 | C1 | `[0, 10]` | `{D1}` | – |
| T3 | C1 | `[0, 10, 20]` | `{D1}` | – |
| T4 | C1 | `[0, 10, 20, 30]` → 4 > 3 | `{D1}` | **VELOCITY** |
| T5 | C2 | `[35]` | `{D1}` | – |
| T6 | C2 | `[100]` | `{D1, D2}` | – |
| T7 | C2 | `[200]` | `{D1, D2, D3}` → 3 ≥ 3 | **DEVICE_HOPPING** |

## Sliding Window with deque

For each new transaction:

1. Add it to the **right** end of the card's deque with `append()`.
2. Remove entries from the **left** end with `popleft()` while they are older than the window.
3. The remaining entries are exactly the transactions inside the time window.

`deque.popleft()` is **O(1)**, while `list.pop(0)` is **O(n)**. That is why a deque is the right choice for sliding windows.

## Concepts Practised

- **collections.deque:** Fast adding and removing at both ends.
- **Sliding Window Algorithm:** Keeping only recent events.
- **Dict of Deques:** One window per card.
- **Sets:** Counting distinct devices and remembering already flagged rules.
- **Tuple Unpacking:** `for txn_id, card, device, timestamp in ordered`.
- **sorted() with a key function:** Processing transactions in time order.
- **Constants:** Rule limits stored in named variables for easy changes.

## Running the Program

From the repository root:

```powershell
uv run python features\t02-list-tuple-dict-and-set\t02-p05-card-fraud-velocity-detector\fraud_detector.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t02-list-tuple-dict-and-set\t02-p05-card-fraud-velocity-detector
uv run mypy features\t02-list-tuple-dict-and-set\t02-p05-card-fraud-velocity-detector\fraud_detector.py
```

## Industry Relevance

Sliding-window rules are the backbone of fraud detection, API rate limiting and login-attempt protection. Banks and payment gateways run checks like these in real time on every transaction.
