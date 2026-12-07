# In-Stock Product Listing

## Problem Overview

An e-commerce storefront needs to display only the products that are currently in stock, with their names shown in **UPPER CASE** on the banner.

The objective is to use a **list comprehension** to filter out products with zero stock and convert the remaining product names to uppercase.

## Requirements

Implement the following function:

```python
in_stock_names(products: list[Product]) -> list[str]
```

The function should:

- Keep only products where `stock > 0`.
- Convert each kept product's name to uppercase using `.upper()`.
- Use a list comprehension.

## Implementation

### Input

```python
[
    {"name": "Laptop", "stock": 5},
    {"name": "Mouse", "stock": 12},
    {"name": "Webcam", "stock": 0},
]
```

### Expected Output

```text
['LAPTOP', 'MOUSE']
```

### How the List Comprehension Works

| Product | Stock > 0? | Result |
| --- | --- | --- |
| Laptop | Yes (5) | `'LAPTOP'` |
| Mouse | Yes (12) | `'MOUSE'` |
| Webcam | No (0) | Skipped |

## Concepts Practised

- **List Comprehension:** Filtering and transforming items in one clear expression.
- **TypedDict:** Describing the exact shape of a product dictionary for `mypy`.
- **String Methods:** Using `.upper()` to format banner text.

## Running the Program

From the repository root:

```powershell
uv run python features\t03-comprehensions\t03-p01-in-stock-product-listing\in_stock_products.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t03-comprehensions\t03-p01-in-stock-product-listing
uv run mypy features\t03-comprehensions\t03-p01-in-stock-product-listing\in_stock_products.py
```

## Industry Relevance

Storefronts, dashboards and APIs constantly filter and reshape lists of records before displaying them. List comprehensions are the standard Pythonic way to express simple filter-and-transform steps cleanly.
