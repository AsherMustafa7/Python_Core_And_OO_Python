# Retail Product Catalog Records

## Problem Overview

A retail catalog stores thousands of product records using `@dataclass(frozen=True)` so they are immutable after loading and can be sorted by price.

## Sample Run

```powershell
uv run python features\t10-dataclasses\t10-p01-retail-product-catalog-records\product_catalog.py
```

```text
['Cable', 'Mouse', 'Keyboard']
FrozenInstanceError: cannot assign to field 'price'
```

## Code Quality Checks

```powershell
uv run ruff check features\t10-dataclasses\t10-p01-retail-product-catalog-records
uv run mypy features\t10-dataclasses\t10-p01-retail-product-catalog-records\product_catalog.py
```

## Industry Relevance

Frozen dataclasses create clean, immutable Data Transfer Objects (DTOs) with almost zero boilerplate.
