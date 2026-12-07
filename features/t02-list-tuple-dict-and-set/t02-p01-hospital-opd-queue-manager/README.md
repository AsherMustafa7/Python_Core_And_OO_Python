# Hospital OPD Queue Manager

## Problem Overview

A hospital outpatient desk (OPD) registers patients in the order they arrive. Emergency cases jump to the front of the queue, and some patients cancel their visit before being seen.

The objective is to process a sequence of desk operations using a Python `list` as a queue, and report who was served and who is still waiting.

## Requirements

Implement the following function:

```python
process_opd(operations: list[tuple[str, ...]]) -> tuple[list[str], list[str]]
```

Supported operations:

| Operation | Meaning | List method used |
| --- | --- | --- |
| `("register", name)` | Add patient at the back of the queue | `append(name)` |
| `("emergency", name)` | Add patient at the front of the queue | `insert(0, name)` |
| `("cancel", name)` | Remove the patient from the queue | `remove(name)` |
| `("next",)` | Serve the first patient in the queue | `pop(0)` |

The function should:

- Return a tuple `(served, waiting)`.
- Ignore a `cancel` for a patient who is not in the queue.
- Ignore `next` when nobody is waiting.
- Raise a `ValueError` for an unknown operation.

## Implementation

### Input

```python
[
    ("register", "Ravi"),
    ("register", "Meena"),
    ("emergency", "Kiran"),
    ("next",),
    ("cancel", "Meena"),
    ("next",),
]
```

### Expected Output

```text
served = ['Kiran', 'Ravi']
waiting = []
```

### Step-by-Step Trace

| Operation | Waiting queue | Served |
| --- | --- | --- |
| register Ravi | `['Ravi']` | `[]` |
| register Meena | `['Ravi', 'Meena']` | `[]` |
| emergency Kiran | `['Kiran', 'Ravi', 'Meena']` | `[]` |
| next | `['Ravi', 'Meena']` | `['Kiran']` |
| cancel Meena | `['Ravi']` | `['Kiran']` |
| next | `[]` | `['Kiran', 'Ravi']` |

## Concepts Practised

- **Lists as Queues:** Using `append`, `insert`, `remove` and `pop`.
- **Tuples:** Each operation is stored as a tuple.
- **Indexing:** `operation[0]` gives the operation name, `operation[1]` the patient.
- **Membership Test:** `name in waiting` before removing.
- **Returning Multiple Values:** Returning and unpacking a tuple `(served, waiting)`.

## Why deque Exists

`list.pop(0)` and `list.insert(0, x)` are **O(n)** operations, because every other element must shift by one position. For a small OPD queue this is fine, but for very large queues Python provides `collections.deque`, where `popleft()` and `appendleft()` are **O(1)**.

## Running the Program

From the repository root:

```powershell
uv run python features\t02-list-tuple-dict-and-set\t02-p01-hospital-opd-queue-manager\opd_queue.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t02-list-tuple-dict-and-set\t02-p01-hospital-opd-queue-manager
uv run mypy features\t02-list-tuple-dict-and-set\t02-p01-hospital-opd-queue-manager\opd_queue.py
```

## Industry Relevance

Queues are everywhere in real systems: hospital tokens, customer support tickets, print jobs and task schedulers. Understanding how a list behaves as a queue, and when it becomes slow, helps in choosing the right data structure.
