# Order with Validated Line Items

## Problem Overview

`LineItem.__post_init__` validates that `qty > 0` and `unit_price >= 0` on construction, so invalid line items can never reach the payment system. `Order.total` computes the order total as a `@property`.

## Sample Run

```powershell
uv run python features\t10-dataclasses\t10-p03-order-with-validated-line-items\order_validation.py
```

```text
1148.0
ValueError: qty must be positive for sku P2
```

## Code Quality Checks

```powershell
uv run ruff check features\t10-dataclasses\t10-p03-order-with-validated-line-items
uv run mypy features\t10-dataclasses\t10-p03-order-with-validated-line-items\order_validation.py
```

## Industry Relevance

Validating invariants in `__post_init__` guarantees that bad data fails fast at object creation time.
