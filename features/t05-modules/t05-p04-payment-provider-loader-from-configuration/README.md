# Payment Provider Loader from Configuration

## Problem Overview

The same checkout code must use Razorpay in India and Stripe elsewhere, chosen from configuration, without importing every provider SDK at startup.

The objective is to place one module per provider under `payments/providers/` (each defining `charge(amount)`), and load the requested provider dynamically with `importlib.import_module`.

## Package Layout

```text
payments/
├── __init__.py
├── loader.py            # get_provider(name), ProviderNotFoundError
└── providers/
    ├── __init__.py
    ├── razorpay.py      # charge(amount)
    └── stripe.py        # charge(amount)
demo.py                  # Runs the sample input
```

## Implementation

### Input

```python
config = {"provider": "razorpay"}
get_provider(config["provider"]).charge(500)
get_provider("paypal")
```

### Expected Output

```text
Charged 500 via razorpay
ProviderNotFoundError: 'paypal' not found. Available: razorpay, stripe
```

## Concepts Practised

- **Dynamic Imports:** Loading modules by name with `importlib.import_module`.
- **Allow-List Validation:** Checking `AVAILABLE_PROVIDERS` before importing.
- **Custom Exceptions:** Raising `ProviderNotFoundError` with available options listed.
- **typing.Protocol:** Describing the expected `charge(amount)` interface for strict `mypy`.

## Running the Program

From the problem folder:

```powershell
cd features\t05-modules\t05-p04-payment-provider-loader-from-configuration
uv run python demo.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t05-modules\t05-p04-payment-provider-loader-from-configuration
uv run mypy features\t05-modules\t05-p04-payment-provider-loader-from-configuration\payments features\t05-modules\t05-p04-payment-provider-loader-from-configuration\demo.py
```

## Industry Relevance

Plugin systems, payment gateways, database drivers and cloud SDK loaders use `importlib.import_module` so applications only load the backend selected by configuration.
