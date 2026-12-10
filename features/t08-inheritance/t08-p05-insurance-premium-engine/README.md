# Insurance Premium Engine with Template Method

## Problem Overview

Both health and motor insurance policies follow the exact same premium calculation workflow (`base_premium + risk_loading - discounts`), while each step differs by product.

An abstract `Policy` class defines the concrete `premium()` Template Method and delegates the three variable steps to subclasses.

## Sample Run

```powershell
uv run python features\t08-inheritance\t08-p05-insurance-premium-engine\insurance_premium.py
```

```text
7500.0
14400.0
```

## Code Quality Checks

```powershell
uv run ruff check features\t08-inheritance\t08-p05-insurance-premium-engine
uv run mypy features\t08-inheritance\t08-p05-insurance-premium-engine\insurance_premium.py
```

## Industry Relevance

The Template Method pattern keeps critical business workflows locked in one place while letting individual products customize specific steps safely.
