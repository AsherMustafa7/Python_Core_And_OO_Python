# Multi-Country Tax Calculators

## Problem Overview

A global SaaS platform computes regional taxes (`IN` 18% GST, `AE` 5% VAT, `US-CA` 7.25% sales tax) using `TaxPolicy` subclasses registered via a `@register(region)` decorator and our `Money` value object.

## Sample Run

```powershell
uv run python features\t09-polymorphism\t09-p05-multi-country-tax-calculators\tax_calculators.py
```

```text
Money(180.00, 'INR')
Money(50.00, 'AED')
Money(72.50, 'USD')
```

## Code Quality Checks

```powershell
uv run ruff check features\t09-polymorphism\t09-p05-multi-country-tax-calculators
uv run mypy features\t09-polymorphism\t09-p05-multi-country-tax-calculators\tax_calculators.py
```

## Industry Relevance

Registry decorators let teams onboard new countries or plugins by simply adding a decorated class without touching existing dispatch logic.
