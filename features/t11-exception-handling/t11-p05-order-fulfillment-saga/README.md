# Order Fulfillment with Rollback of Completed Steps

## Problem Overview

An order fulfillment Saga runs `reserve_stock`, `charge_card`, and `create_shipment`. When `create_shipment` fails, the Saga runner executes the compensating actions (`refund`, `release_stock`) of all completed steps in reverse order.

## Sample Run

```powershell
uv run python features\t11-exception-handling\t11-p05-order-fulfillment-saga\order_saga.py
```

```text
['reserve_stock:ok', 'charge_card:ok', 'create_shipment:FAILED', 'refund:ok', 'release_stock:ok']
```

## Code Quality Checks

```powershell
uv run ruff check features\t11-exception-handling\t11-p05-order-fulfillment-saga
uv run mypy features\t11-exception-handling\t11-p05-order-fulfillment-saga\order_saga.py
```

## Industry Relevance

Compensating transactions (the Saga pattern) are the standard way distributed microservices maintain consistency when a downstream step fails.
