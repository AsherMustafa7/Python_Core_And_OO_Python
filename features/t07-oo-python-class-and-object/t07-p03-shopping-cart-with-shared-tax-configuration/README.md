# Shopping Cart with Shared Tax Configuration

## Problem Overview

A retailer applies a single shared GST rate (`TAX_RATE = 0.18`) across all shopping carts so updating the tax rate only requires changing one class attribute.

## Requirements

- Class attribute `TAX_RATE = 0.18`
- Instance list `items` and `add_item(name, price, qty)`
- `@classmethod from_items(items)` factory constructor
- `@staticmethod format_money(value)` helper
- `@property` methods: `subtotal`, `tax`, `total`

## Sample Run

```powershell
uv run python features\t07-oo-python-class-and-object\t07-p03-shopping-cart-with-shared-tax-configuration\shopping_cart.py
```

```text
150 27.0 177.0
```

## Code Quality Checks

```powershell
uv run ruff check features\t07-oo-python-class-and-object\t07-p03-shopping-cart-with-shared-tax-configuration
uv run mypy features\t07-oo-python-class-and-object\t07-p03-shopping-cart-with-shared-tax-configuration\shopping_cart.py
```

## Industry Relevance

Understanding class vs instance attributes, `@classmethod` factories, `@staticmethod` utilities, and computed `@property` values is core to clean object-oriented Python.
