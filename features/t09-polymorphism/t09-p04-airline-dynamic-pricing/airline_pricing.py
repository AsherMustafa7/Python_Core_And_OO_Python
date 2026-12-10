# Problem 9.4 - Airline Dynamic Pricing Strategies (Hard)
#
# What we have to do:
#     An airline adjusts ticket fares with multiple pluggable rules:
#         - LastMinute : +40% when days_to_departure <= 7
#         - EarlyBird  : -15% when days_to_departure > 60
#         - Loyalty    : -5% when tier == "Gold"
#
#     Implement a PricingStrategy interface and price(base, context, strategies)
#     that applies all matching strategies in order.
#
#     Sample Input :
#         price(5000, context={"days_to_departure": 3, "tier": "Gold"},
#               strategies=[EarlyBird(), LastMinute(), Loyalty()])
#     Sample Output:
#         6650.0
#
# Hint:
#     - Each strategy class implements apply(fare, context) -> float.
#     - If a strategy's condition does not match the context, it simply
#       returns the fare unchanged.

from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    @abstractmethod
    def apply(self, fare: float, context: dict[str, object]) -> float: ...


class LastMinute(PricingStrategy):
    def apply(self, fare: float, context: dict[str, object]) -> float:
        days = context.get("days_to_departure", 0)
        if isinstance(days, int) and days <= 7:
            return fare * 1.40
        return fare


class EarlyBird(PricingStrategy):
    def apply(self, fare: float, context: dict[str, object]) -> float:
        days = context.get("days_to_departure", 0)
        if isinstance(days, int) and days > 60:
            return fare * 0.85
        return fare


class Loyalty(PricingStrategy):
    def apply(self, fare: float, context: dict[str, object]) -> float:
        if context.get("tier") == "Gold":
            return fare * 0.95
        return fare


def price(
    base: float,
    context: dict[str, object],
    strategies: list[PricingStrategy],
) -> float:
    # Apply every strategy in order to the running fare
    fare = float(base)
    for strategy in strategies:
        fare = strategy.apply(fare, context)
    return round(fare, 2)


# Sample run from the problem statement
if __name__ == "__main__":
    result = price(
        5000,
        context={"days_to_departure": 3, "tier": "Gold"},
        strategies=[EarlyBird(), LastMinute(), Loyalty()],
    )
    print(result)
