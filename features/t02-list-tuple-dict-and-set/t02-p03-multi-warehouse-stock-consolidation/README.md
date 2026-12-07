# Multi-Warehouse Stock Consolidation

## Problem Overview

A retailer keeps stock counts for each SKU (product code) in two separate warehouses. The business needs a single consolidated view of the stock and an alert that lists the products that must be reordered.

The objective is to merge two dictionaries by adding the quantities of matching SKUs, and then report the SKUs whose total stock is at or below the reorder level.

## Requirements

Implement the following functions:

```python
merge_stock(wh_a: dict[str, int], wh_b: dict[str, int]) -> dict[str, int]
find_low_stock(stock: dict[str, int], reorder_level: int) -> list[str]
```

The program should:

- Add the quantities of SKUs that appear in both warehouses.
- Keep SKUs that appear in only one warehouse.
- Return SKUs with quantity **less than or equal to** the reorder level.
- Return the low-stock SKUs in sorted order.

## Implementation

### Input

```python
wh_a = {"SKU1": 10, "SKU2": 0, "SKU3": 5}
wh_b = {"SKU1": 4, "SKU3": 2, "SKU4": 9}
reorder_level = 7
```

### Expected Output

```text
merged = {'SKU1': 14, 'SKU2': 0, 'SKU3': 7, 'SKU4': 9}
low_stock = ['SKU2', 'SKU3']
```

### How the Merge Works

| SKU | Warehouse A | Warehouse B | Merged | Low stock (≤ 7)? |
| --- | --- | --- | --- | --- |
| SKU1 | 10 | 4 | 14 | No |
| SKU2 | 0 | – | 0 | Yes |
| SKU3 | 5 | 2 | 7 | Yes |
| SKU4 | – | 9 | 9 | No |

## Concepts Practised

- **Dictionaries:** Mapping each SKU to its quantity.
- **dict.items():** Looping over keys and values together.
- **dict.get(key, default):** Reading a value safely, using `0` when the SKU is missing.
- **Lists and sort():** Building and sorting the low-stock report.

## Alternative: collections.Counter

Python's `collections.Counter` is a dictionary made for counting, and it can add two counts directly:

```python
from collections import Counter

merged = Counter(wh_a) + Counter(wh_b)
```

Note that `Counter` addition **drops** items whose total is zero or less, so `SKU2` would disappear. That is why this solution uses a plain dict with `get()`, which keeps every SKU.

## Running the Program

From the repository root:

```powershell
uv run python features\t02-list-tuple-dict-and-set\t02-p03-multi-warehouse-stock-consolidation\warehouse_stock.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t02-list-tuple-dict-and-set\t02-p03-multi-warehouse-stock-consolidation
uv run mypy features\t02-list-tuple-dict-and-set\t02-p03-multi-warehouse-stock-consolidation\warehouse_stock.py
```

## Industry Relevance

Retail and e-commerce companies hold stock in many locations. Consolidating counts and raising reorder alerts are everyday inventory tasks, and dictionaries are the natural tool for key-based data like SKUs.
