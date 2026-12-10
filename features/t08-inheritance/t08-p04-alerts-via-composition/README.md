# Escaping Class Explosion: Alerts via Composition

## Problem Overview

Combining channels (Email, SMS, Slack) and priorities (Normal, Urgent) via inheritance causes class explosion (`M × N` classes). Refactoring to composition (`Alert(channel, priority)`) reduces this to `M + N` small classes.

## Trade-off Note

- **Inheritance (`EmailAlert`, `UrgentSmsAlert`, ...):** Adding 1 new priority forces creating a new subclass for every channel.
- **Composition (`Alert(channel, priority)`):** Channels and priorities vary independently, making the system far easier to extend and maintain.

## Sample Run

```powershell
uv run python features\t08-inheritance\t08-p04-alerts-via-composition\alerts_composition.py
```

```text
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report
```

## Code Quality Checks

```powershell
uv run ruff check features\t08-inheritance\t08-p04-alerts-via-composition
uv run mypy features\t08-inheritance\t08-p04-alerts-via-composition\alerts_composition.py
```

## Industry Relevance

"Favor composition over inheritance" is one of the most important principles in object-oriented design.
