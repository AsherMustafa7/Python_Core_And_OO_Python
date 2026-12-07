# Problem 5.4 - Payment Provider Loader from Configuration (Intermediate)
#
# What we have to do:
#     The same checkout code must use Razorpay in India and Stripe elsewhere,
#     chosen by a config value, WITHOUT importing every provider at startup.
#
#     - Under payments/providers/, keep one module per provider, each with
#       charge(amount).
#     - Write get_provider(name) using importlib.import_module.
#     - Unknown provider names must raise ProviderNotFoundError listing the
#       available providers.
#
#     Sample Input :
#         config = {"provider": "razorpay"}
#         get_provider(config["provider"]).charge(500)
#         get_provider("paypal")
#     Sample Output:
#         Charged 500 via razorpay
#         ProviderNotFoundError: 'paypal' not found. Available: razorpay, stripe
#
# Hint:
#     - importlib.import_module("payments.providers." + name) loads ONLY
#       the requested module at runtime.
#     - Validate the provider name against AVAILABLE_PROVIDERS first so we
#       never try to import arbitrary module names.

import importlib
from typing import Protocol, cast

# Providers supported by this application
AVAILABLE_PROVIDERS: tuple[str, ...] = ("razorpay", "stripe")


class ProviderNotFoundError(Exception):
    # Raised when a config asks for a payment provider that does not exist
    pass


class PaymentProvider(Protocol):
    # Every provider module must define a charge(amount) function
    def charge(self, amount: int) -> str: ...


def get_provider(name: str) -> PaymentProvider:
    # Reject unknown provider names with a helpful error message
    if name not in AVAILABLE_PROVIDERS:
        available = ", ".join(AVAILABLE_PROVIDERS)
        raise ProviderNotFoundError(f"'{name}' not found. Available: {available}")

    # Dynamically import only the requested provider module
    module = importlib.import_module(f"payments.providers.{name}")
    return cast("PaymentProvider", module)
