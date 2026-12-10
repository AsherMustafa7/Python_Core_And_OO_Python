# Problem 9.5 - Multi-Country Tax Calculators (Hard)
#
# What we have to do:
#     A global SaaS company charges different taxes by region:
#         - India (IN)       : 18% GST
#         - UAE (AE)         : 5% VAT
#         - California (US-CA): 7.25% sales tax
#
#     Build TaxPolicy implementations, a @register("IN") registry decorator,
#     and tax_for(region, amount: Money) -> Money using Money. Unknown
#     regions must raise UnknownRegionError.
#
#     Sample Input :
#         tax_for("IN", Money(Decimal("1000"), "INR"))
#         tax_for("AE", Money(Decimal("1000"), "AED"))
#         tax_for("US-CA", Money(Decimal("1000"), "USD"))
#     Sample Output:
#         Money(180.00, 'INR')
#         Money(50.00, 'AED')
#         Money(72.50, 'USD')
#
# Hint:
#     - Keep a module-level dict TAX_REGISTRY: dict[str, TaxPolicy] = {}.
#     - The @register("IN") decorator creates an instance of the decorated
#       TaxPolicy class and stores it in TAX_REGISTRY["IN"].
#     - Adding a new country never requires editing tax_for()!

from abc import ABC, abstractmethod
from collections.abc import Callable
from decimal import Decimal


class UnknownRegionError(Exception):
    # Raised when no tax policy is registered for the requested region
    pass


class Money:
    # Immutable Money value object (from Problem 7.5)
    def __init__(self, amount: Decimal, currency: str) -> None:
        self._amount = amount.quantize(Decimal("0.01"))
        self._currency = currency.upper()

    @property
    def amount(self) -> Decimal:
        return self._amount

    @property
    def currency(self) -> str:
        return self._currency

    def __repr__(self) -> str:
        return f"Money({self._amount}, {self._currency!r})"


class TaxPolicy(ABC):
    @abstractmethod
    def calculate_tax(self, amount: Money) -> Money: ...


# Registry mapping region code -> TaxPolicy instance
TAX_REGISTRY: dict[str, TaxPolicy] = {}


def register(region: str) -> Callable[[type[TaxPolicy]], type[TaxPolicy]]:
    # Decorator that registers a TaxPolicy subclass under the given region
    def decorator(policy_cls: type[TaxPolicy]) -> type[TaxPolicy]:
        TAX_REGISTRY[region] = policy_cls()
        return policy_cls

    return decorator


@register("IN")
class IndiaGstPolicy(TaxPolicy):
    def calculate_tax(self, amount: Money) -> Money:
        return Money(amount.amount * Decimal("0.18"), amount.currency)


@register("AE")
class UaeVatPolicy(TaxPolicy):
    def calculate_tax(self, amount: Money) -> Money:
        return Money(amount.amount * Decimal("0.05"), amount.currency)


@register("US-CA")
class CaliforniaSalesTaxPolicy(TaxPolicy):
    def calculate_tax(self, amount: Money) -> Money:
        return Money(amount.amount * Decimal("0.0725"), amount.currency)


def tax_for(region: str, amount: Money) -> Money:
    if region not in TAX_REGISTRY:
        raise UnknownRegionError(f"No tax policy registered for region: {region}")
    policy = TAX_REGISTRY[region]
    return policy.calculate_tax(amount)


# Sample runs from the problem statement
if __name__ == "__main__":
    print(tax_for("IN", Money(Decimal(1000), "INR")))
    print(tax_for("AE", Money(Decimal(1000), "AED")))
    print(tax_for("US-CA", Money(Decimal(1000), "USD")))
