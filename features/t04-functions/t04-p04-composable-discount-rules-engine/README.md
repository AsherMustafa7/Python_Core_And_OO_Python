# Composable Discount Rules Engine

## Problem Overview

Marketing changes discount campaigns every week. Writing a new `if/elif` branch for every promotion makes the codebase messy and fragile.

The objective is to build small **rule factory functions** (`percent_off`, `flat_off`, `min_price`) using **closures**, and an `apply_discounts` pipeline that runs any list of rules in order.

## Requirements

Implement the following functions:

```python
percent_off(pct: float) -> Callable[[float], float]
flat_off(amount: float) -> Callable[[float], float]
min_price(floor: float) -> Callable[[float], float]
apply_discounts(price: float, rules: list[Callable[[float], float]]) -> float
```

The program should:

- Return a new rule function from each factory.
- Apply all rules in the exact order they appear in `rules`.

## Implementation

### Input

```python
campaign = [percent_off(10), flat_off(100), min_price(500)]
apply_discounts(2000.0, campaign)
apply_discounts(550.0, campaign)
```

### Expected Output

```text
1700.0
500.0
```

### Step-by-Step Trace

| Starting Price | After `percent_off(10)` | After `flat_off(100)` | After `min_price(500)` |
| --- | --- | --- | --- |
| `2000.0` | `1800.0` | `1700.0` | `1700.0` |
| `550.0` | `495.0` | `395.0` | `500.0` |

## Concepts Practised

- **First-Class Functions:** Passing functions inside lists and returning functions from functions.
- **Closures:** Inner `apply()` functions remembering `pct`, `amount`, or `floor` from the outer factory.
- **Pipeline Pattern:** Feeding the output of one rule into the next rule.
- **Type Aliases:** `DiscountRule = Callable[[float], float]` for clean type hints.

## Running the Program

From the repository root:

```powershell
uv run python features\t04-functions\t04-p04-composable-discount-rules-engine\discount_engine.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t04-functions\t04-p04-composable-discount-rules-engine
uv run mypy features\t04-functions\t04-p04-composable-discount-rules-engine\discount_engine.py
```

## Industry Relevance

Pricing engines, validation pipelines and data-cleaning workflows rely on composable functions so business teams can mix and match rules without rewriting core engine logic.
