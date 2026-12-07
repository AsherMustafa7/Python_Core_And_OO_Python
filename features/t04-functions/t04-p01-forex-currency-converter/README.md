# Forex Currency Converter

## Problem Overview

A travel-booking site converts prices into the traveller's currency and deducts an optional service fee charged by the payment partner.

The objective is to write a `convert` function that uses **default arguments** for common currencies and a **keyword-only argument** (`fee_pct`) so callers cannot accidentally pass the fee in the wrong position.

## Requirements

Implement the following function:

```python
convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: dict[tuple[str, str], float] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float
```

The function should:

- Use a default rate table where `("USD", "INR")` is `83.0`.
- Require `fee_pct` to be passed as a keyword argument (after `*`).
- Reject negative `amount` or `fee_pct` with `ValueError`.
- Return the final converted amount rounded to 2 decimal places.

## Implementation

### Input

```python
convert(100)
convert(100, fee_pct=1.5)
```

### Expected Output

```text
8300.00
8175.50
```

### Calculation

```text
100 USD x 83.0      = 8300.00 INR
1.5% fee on 8300.00 =  124.50 INR
Final amount        = 8175.50 INR
```

## Concepts Practised

- **Default Arguments:** `from_cur="USD"`, `to_cur="INR"`, `fee_pct=0.0`.
- **Keyword-Only Arguments (`*`):** Forces callers to write `fee_pct=1.5` explicitly.
- **Avoiding Mutable Defaults:** Using `rates=None` instead of `rates={...}` in the signature.
- **Input Validation:** Rejecting negative numbers and unknown currency pairs.

## Running the Program

From the repository root:

```powershell
uv run python features\t04-functions\t04-p01-forex-currency-converter\forex_converter.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t04-functions\t04-p01-forex-currency-converter
uv run mypy features\t04-functions\t04-p01-forex-currency-converter\forex_converter.py
```

## Industry Relevance

Payment and booking APIs often have optional settings like fees, taxes or timeouts. Making those parameters keyword-only prevents bugs where arguments are passed in the wrong order.
