# Memory-Efficient Revenue Aggregation

## Problem Overview

A finance job crashed with an out-of-memory error while summing a million-row order file using a list comprehension. Switching to a **generator expression** solved the problem.

The objective is to generate `1,000,000` orders (`amount = i % 2000`), sum all amounts greater than `1000` using both a list comprehension and a generator expression, and measure the peak memory of each with `tracemalloc`.

## Requirements

Implement the following functions:

```python
total_with_list(n: int) -> tuple[int, float]
total_with_generator(n: int) -> tuple[int, float]
```

The program should:

- Compute the exact total of amounts above `1000` for `n = 1_000_000`.
- Verify both approaches produce the same total (`749250000`).
- Measure peak memory usage in MB using `tracemalloc` for both and print the difference.

## Implementation

### Input

```python
n = 1_000_000
```

### Expected Output

```text
Total revenue (amount > 1000): 749250000
List comprehension peak memory  : 38.63 MB
Generator expression peak memory: 0.0008 MB
Memory saved by the generator   : 38.63 MB
```

> The total (`749250000`) is always exact. The memory figures depend on your machine and Python version.

## Why Generator Expressions Save Memory

| Approach | Syntax | How it works |
| --- | --- | --- |
| List comprehension | `[x for x in ...]` | Builds and stores the **entire list** in memory first. |
| Generator expression | `(x for x in ...)` | **Lazy evaluation** — produces one item at a time on demand. |

When you only need to pass values into `sum()`, `min()`, `max()` or a `for` loop, a generator expression avoids storing millions of temporary numbers in RAM.

## Concepts Practised

- **Generator Expressions:** Lazy evaluation using `( ... )` instead of `[ ... ]`.
- **Chaining Generators:** Feeding one generator directly into another.
- **tracemalloc:** Measuring current and peak memory allocations in Python.
- **Underscore Prefix (`_current`):** Marking an intentionally unused unpacked variable.

## Running the Program

From the repository root:

```powershell
uv run python features\t03-comprehensions\t03-p05-memory-efficient-revenue-aggregation\revenue_aggregation.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t03-comprehensions\t03-p05-memory-efficient-revenue-aggregation
uv run mypy features\t03-comprehensions\t03-p05-memory-efficient-revenue-aggregation\revenue_aggregation.py
```

## Industry Relevance

Data pipelines, ETL jobs and log processors routinely handle millions of records. Understanding lazy evaluation and profiling memory with `tracemalloc` prevents out-of-memory crashes in production.
