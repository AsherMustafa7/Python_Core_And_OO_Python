# E-Commerce Toolkit Package Layout

## Problem Overview

An e-commerce platform's shared library grew into a single 2,000-line file. The team needs to split it into a clean multi-package layout with an explicit public API.

The objective is to create an `ecom` package with `pricing` (`tax.py`, `discount.py`) and `inventory` (`stock.py`) sub-packages, using `__init__.py` and relative imports to expose `calculate_total` at the top level.

## Package Layout

```text
ecom/
├── __init__.py          # Exposes calculate_total via relative imports
├── pricing/
│   ├── __init__.py
│   ├── tax.py           # gst(amount, gst_rate)
│   └── discount.py      # apply_discount(amount, discount_pct)
└── inventory/
    ├── __init__.py
    └── stock.py         # is_in_stock(quantity)
```

## Implementation

### Input

```powershell
uv run python -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
uv run python -c "from ecom.pricing.tax import gst; print(gst(1000))"
```

### Expected Output

```text
1180.0
180.0
```

## Concepts Practised

- **Packages & Sub-Packages:** Organizing related modules into folders with `__init__.py`.
- **Relative Imports:** Using `from .pricing.tax import gst` inside the package.
- **Public API Surface (`__all__`):** Exposing `calculate_total` directly from `ecom`.

## Running the Program

From the problem folder:

```powershell
cd features\t05-modules\t05-p03-ecommerce-toolkit-package-layout
uv run python -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
uv run python -c "from ecom.pricing.tax import gst; print(gst(1000))"
```

## Code Quality Checks

```powershell
uv run ruff check features\t05-modules\t05-p03-ecommerce-toolkit-package-layout
uv run mypy features\t05-modules\t05-p03-ecommerce-toolkit-package-layout\ecom
```

## Industry Relevance

Well-structured packages keep large codebases maintainable and let callers import high-level functions from the package root without needing to know internal file paths.
