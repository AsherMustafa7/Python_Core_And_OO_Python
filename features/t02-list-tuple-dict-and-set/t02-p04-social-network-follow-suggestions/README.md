# Social Network Follow Suggestions

## Problem Overview

A social media app suggests new people to follow by looking at who the people you already follow are following ("friends of friends").

The objective is to use a **dictionary of sets** to find accounts the user does not follow yet, and rank them by how many of the user's followees follow them.

## Requirements

Implement the following function:

```python
suggest_follows(follows: dict[str, set[str]], user: str) -> list[tuple[str, int]]
```

The function should:

- Only suggest people the user does **not** already follow.
- Never suggest the user themselves.
- Count how many of the user's followees follow each suggested person.
- Sort the result by count (highest first), then by name (A to Z) when counts are equal.
- Return an empty list for an unknown user.

## Implementation

### Input

```python
follows = {
    "asha": {"ravi", "meena", "kiran"},
    "ravi": {"meena", "john"},
    "meena": {"john", "kiran", "priya"},
    "kiran": {"asha"},
}
user = "asha"
```

### Expected Output

```text
[('john', 2), ('priya', 1)]
```

### How the Suggestions Are Found

Asha follows `{ravi, meena, kiran}`.

| Followee | They follow | After removing people Asha follows and Asha herself |
| --- | --- | --- |
| ravi | `{meena, john}` | `{john}` |
| meena | `{john, kiran, priya}` | `{john, priya}` |
| kiran | `{asha}` | `{}` |

Counting the results gives `john = 2` and `priya = 1`.

## Concepts Practised

- **Sets:** Storing unique followees for each person.
- **Set Difference (`a - b`):** Removing people the user already follows.
- **set.discard():** Removing the user without an error if they are not present.
- **Dict of Sets:** Representing a follow graph.
- **dict.get():** Counting suggestions safely.
- **Sorting with a key function:** Ranking by count, then name.

## Running the Program

From the repository root:

```powershell
uv run python features\t02-list-tuple-dict-and-set\t02-p04-social-network-follow-suggestions\follow_suggestions.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t02-list-tuple-dict-and-set\t02-p04-social-network-follow-suggestions
uv run mypy features\t02-list-tuple-dict-and-set\t02-p04-social-network-follow-suggestions\follow_suggestions.py
```

## Industry Relevance

"People you may know" and "Who to follow" features on platforms like LinkedIn, Instagram and X are built on this kind of graph thinking. Sets make these lookups fast and naturally avoid duplicates.
