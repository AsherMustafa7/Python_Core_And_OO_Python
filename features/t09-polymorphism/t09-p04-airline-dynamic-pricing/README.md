# Airline Dynamic Pricing Strategies

## Problem Overview

An airline adjusts fares using pluggable `PricingStrategy` rules (`LastMinute`, `EarlyBird`, `Loyalty`) applied in sequence by `price(base, context, strategies)`.

## Sample Run

```powershell
uv run python features\t09-polymorphism\t09-p04-airline-dynamic-pricing\airline_pricing.py
```

```text
6650.0
```

## Code Quality Checks

```powershell
uv run ruff check features\t09-polymorphism\t09-p04-airline-dynamic-pricing
uv run mypy features\t09-polymorphism\t09-p04-airline-dynamic-pricing\airline_pricing.py
```

## Industry Relevance

The Strategy pattern lets revenue-management teams add, reorder or retire pricing rules cleanly without editing the core fare engine.
