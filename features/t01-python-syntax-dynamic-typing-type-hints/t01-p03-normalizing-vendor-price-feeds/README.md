# Normalizing Vendor Price Feeds

## Problem Overview

A marketplace receives product prices from multiple vendors. These vendors may provide prices in different formats, such as integers, floating-point numbers, strings containing commas or extra whitespace, or missing values.

The objective is to normalize these inconsistent price values into a consistent `Decimal` representation with exactly two decimal places.

## Requirements

Implement the following function:

```python
normalize_price(value: float | str | None) -> Decimal | None
```

> In Python type hints, `float` also accepts `int` values, so `float | str | None` covers integers, floats, strings and `None`.

The function should:

- Accept integers, floats, strings, or `None`.
- Remove leading and trailing whitespace from string values.
- Remove commas from string values.
- Convert valid price values into `Decimal`.
- Ensure the resulting price has exactly two decimal places.
- Return `None` when the input is `None`.
- Raise a `TypeError` when the input has an unsupported type.

## Implementation

The solution uses Python's `decimal.Decimal` class to represent monetary values accurately.

### Input

```python
prices = [499, 499.5, "1,299.00", " 79 ", None]
```

### Expected Output

```python
[Decimal("499.00"), Decimal("499.50"), Decimal("1299.00"), Decimal("79.00"), None]
```

## Concepts Practised

- **Dynamic Typing:** Handling values that can arrive in different data types.
- **Type Hints:** Defining accepted input and return types using Python annotations.
- **Union Types:** Using `|` to specify multiple accepted types.
- **None:** Representing a missing or absent value.
- **isinstance():** Checking the runtime type of an object.
- **String Methods:** Using `strip()` and `replace()` to clean vendor-provided strings.
- **Decimal:** Representing monetary values without the usual binary floating-point approximation issues.
- **TypeError:** Raising an exception when an unsupported input type is received.
- **quantize():** Formatting a Decimal value to a specified decimal scale.

## Why Decimal?

Floating-point numbers can introduce precision issues when representing decimal fractions. Since prices are monetary values, `Decimal` is more suitable for this task.

Converting through `str(value)` before constructing a `Decimal` also avoids directly importing the binary approximation of a float.

## Running the Program

From the repository root:

```powershell
uv run python features\t01-python-syntax-dynamic-typing-type-hints\t01-p03-normalizing-vendor-price-feeds\vendor_price.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t01-python-syntax-dynamic-typing-type-hints\t01-p03-normalizing-vendor-price-feeds
uv run mypy features\t01-python-syntax-dynamic-typing-type-hints\t01-p03-normalizing-vendor-price-feeds\vendor_price.py
```

## Industry Relevance

Real-world marketplaces and payment systems receive data from multiple external vendors. Normalizing inconsistent inputs helps maintain predictable data formats and reduces errors when processing monetary values.