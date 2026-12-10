# Vehicle Rental Pricing

## Problem Overview

A rental company rents cars (Rs. 2,000/day + Rs. 300/day mandatory insurance) and bikes (Rs. 500/day, no insurance). Both inherit from a common `Vehicle` base class.

## Sample Run

```powershell
uv run python features\t08-inheritance\t08-p01-vehicle-rental-pricing\vehicle_rental.py
```

```text
6900
1500
```

## Code Quality Checks

```powershell
uv run ruff check features\t08-inheritance\t08-p01-vehicle-rental-pricing
uv run mypy features\t08-inheritance\t08-p01-vehicle-rental-pricing\vehicle_rental.py
```

## Industry Relevance

Basic inheritance and method overriding (`super().rent_cost(days)`) let subclasses specialize pricing rules without duplicating base logic.
