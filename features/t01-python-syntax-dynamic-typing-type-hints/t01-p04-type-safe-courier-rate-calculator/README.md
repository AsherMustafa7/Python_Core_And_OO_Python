# Type-Safe Courier Rate Calculator

## Problem Overview

A logistics company suffered an outage when a developer passed `'overnight'` as a service type that did not exist. Because Python is dynamically typed, the mistake was only discovered at runtime, in production.

The objective is to write a shipping cost calculator whose parameters are strictly typed using `Literal`, so that **mypy** catches invalid values before the code is ever deployed.

## Requirements

Implement the following function:

```python
ship_cost(
    service: Literal["standard", "express"],
    weight_kg: float,
    zone: Literal["local", "national"],
    insured: bool = False,
) -> Decimal
```

### Rates

| Rule | Charge |
| --- | --- |
| Standard service | Base Rs. 40 + Rs. 12 per kg |
| Express service | Base Rs. 90 + Rs. 20 per kg |
| National zone | Cost multiplied by 1.5 |
| Insurance | Adds 2 percent |

The function should:

- Accept only `"standard"` or `"express"` as the service.
- Accept only `"local"` or `"national"` as the zone.
- Reject a weight that is zero or negative with a `ValueError`.
- Return the final cost as a `Decimal` rounded to 2 decimal places.

## Implementation

### Input

```python
ship_cost("express", 2.5, "national", insured=True)
```

### Expected Output

```text
Decimal('214.20')
```

### Calculation

```text
Base cost      : 90 + (2.5 x 20) = 140
National zone  : 140 x 1.5       = 210
Insurance (2%) : 210 + 4.20      = 214.20
```

## mypy Rejecting an Invalid Service

At the bottom of `courier_rate.py` there is a commented-out line:

```python
# ship_cost("overnight", 2.5, "national")
```

Uncomment it and run mypy:

```powershell
uv run mypy features\t01-python-syntax-dynamic-typing-type-hints\t01-p04-type-safe-courier-rate-calculator\courier_rate.py
```

mypy stops the mistake before the program is ever run:

```text
error: Argument 1 to "ship_cost" has incompatible type "Literal['overnight']"; expected "Literal['standard', 'express']"  [arg-type]
Found 1 error in 1 file (checked 1 source file)
```

## Concepts Practised

- **Literal Types:** Restricting a parameter to a fixed set of exact values.
- **Type Aliases:** Giving a reusable name (`ServiceType`, `ZoneType`) to a `Literal` type.
- **Default Arguments:** `insured: bool = False`.
- **Keyword Arguments:** Calling with `insured=True` for readability.
- **Decimal:** Accurate money calculations without float rounding errors.
- **quantize() with ROUND_HALF_UP:** Rounding money to 2 decimal places.
- **Static Analysis:** Using mypy as a safety net in a dynamic language.

## Running the Program

From the repository root:

```powershell
uv run python features\t01-python-syntax-dynamic-typing-type-hints\t01-p04-type-safe-courier-rate-calculator\courier_rate.py
```

Output:

```text
Decimal('214.20')
Decimal('52.00')
Decimal('114.00')
```

## Code Quality Checks

```powershell
uv run ruff check features\t01-python-syntax-dynamic-typing-type-hints\t01-p04-type-safe-courier-rate-calculator
uv run mypy features\t01-python-syntax-dynamic-typing-type-hints\t01-p04-type-safe-courier-rate-calculator\courier_rate.py
```

## Industry Relevance

Shipping, payment and booking systems rely on a fixed set of allowed options. Encoding those options as `Literal` types lets static analysis catch typos and invalid values during development, preventing costly production outages.
