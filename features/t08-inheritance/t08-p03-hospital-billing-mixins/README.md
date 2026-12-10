# Audit, Timestamp and Soft-Delete Mixins for Hospital Billing

## Problem Overview

Hospital invoices need audit logging, timestamping and soft-delete checks on every `save()`. Cooperative mixins let multiple models share these behaviors cleanly using Python's Method Resolution Order (MRO).

## Sample Run

```powershell
uv run python features\t08-inheritance\t08-p03-hospital-billing-mixins\billing_mixins.py
```

```text
['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']
['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

## Code Quality Checks

```powershell
uv run ruff check features\t08-inheritance\t08-p03-hospital-billing-mixins
uv run mypy features\t08-inheritance\t08-p03-hospital-billing-mixins\billing_mixins.py
```

## Industry Relevance

Cooperative `super()` mixins are heavily used in frameworks like Django and Django REST Framework to compose reusable model and view behaviors.
