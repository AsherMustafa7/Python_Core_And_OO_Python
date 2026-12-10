# Checkout with Card, UPI and Wallet

## Problem Overview

A checkout page supports `CardPayment` (2% fee), `UpiPayment` (no fee) and `WalletPayment` (deducts from balance) using pure **duck typing** (`pay(amount) -> str`) with `typing.Protocol`.

## Sample Run

```powershell
uv run python features\t09-polymorphism\t09-p02-checkout-payment-methods\checkout.py
```

```text
['Card ****1234 charged 500.00 (fee 10.00)', 'UPI asha@upi paid 500.00 (fee 0.00)', 'Wallet debited 500.00 (balance left 200.00)']
```

## Code Quality Checks

```powershell
uv run ruff check features\t09-polymorphism\t09-p02-checkout-payment-methods
uv run mypy features\t09-polymorphism\t09-p02-checkout-payment-methods\checkout.py
```

## Industry Relevance

Duck typing and `Protocol` keep checkout code open for new payment methods and closed for modification (Open-Closed Principle).
