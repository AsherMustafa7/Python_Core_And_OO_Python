# Multi-Channel Alert Dispatcher

## Problem Overview

An operations team sends the same alert message to multiple on-call engineers across different channels (such as SMS or email), often attaching extra metadata like `region` or a ticket ID.

The objective is to use `*args` (`*recipients`) and `**kwargs` (`**metadata`) to build a flexible `notify` function that creates one dispatch record per recipient.

## Requirements

Implement the following function:

```python
notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: object,
) -> list[dict[str, object]]
```

The function should:

- Accept any number of recipients via `*recipients`.
- Default `priority` to `"normal"` (keyword-only because it follows `*recipients`).
- Copy all extra `**metadata` key-value pairs into every recipient's record.
- Return a list of dispatch dictionaries.

## Implementation

### Input

```python
notify("sms", "Server down", "ops1", "ops2", priority="high", region="south")
```

### Expected Output

```text
[{'channel': 'sms', 'to': 'ops1', 'msg': 'Server down', 'priority': 'high', 'region': 'south'}, {'channel': 'sms', 'to': 'ops2', 'msg': 'Server down', 'priority': 'high', 'region': 'south'}]
```

## Concepts Practised

- **`*args` (`*recipients`):** Collecting a variable number of positional arguments as a tuple.
- **Keyword-Only Default:** Placing `priority="normal"` after `*recipients`.
- **`**kwargs` (`**metadata`):** Collecting arbitrary extra keyword arguments as a dictionary.
- **Independent Copies:** Building a separate dictionary per recipient so modifying one record never affects another.

## Running the Program

From the repository root:

```powershell
uv run python features\t04-functions\t04-p03-multi-channel-alert-dispatcher\alert_dispatcher.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t04-functions\t04-p03-multi-channel-alert-dispatcher
uv run mypy features\t04-functions\t04-p03-multi-channel-alert-dispatcher\alert_dispatcher.py
```

## Industry Relevance

Internal notification, logging and monitoring libraries use `*args` and `**kwargs` so callers can pass variable targets and custom tags without changing the function signature every time a new tag is needed.
