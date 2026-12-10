# Problem 7.5 - Money Value Object for a Billing System (Hard)
#
# What we have to do:
#     A billing platform lost money because amounts in different currencies
#     were added together as plain numbers. Build an immutable Money value
#     object that refuses invalid cross-currency arithmetic.
#
#     Implement Money(amount: Decimal, currency: str) with:
#         - __add__, __sub__, __mul__ (by int)
#         - __eq__, __lt__, __hash__, __repr__
#         - CurrencyMismatchError when combining different currencies
#         - Immutable and usable in sets and as dict keys
#
#     Sample Input :
#         a = Money(Decimal("100.00"), "INR")
#         b = Money(Decimal("50.50"), "INR")
#         print(a + b)
#         print(a * 3)
#         print(sorted([a, b]))
#         Money(Decimal("1"), "USD") + a
#     Sample Output:
#         Money(150.50, 'INR')
#         Money(300.00, 'INR')
#         [Money(50.50, 'INR'), Money(100.00, 'INR')]
#         CurrencyMismatchError: cannot add USD to INR
#
# Hint:
#     - Store _amount and _currency behind read-only @property methods so
#       callers cannot change them after creation.
#     - __hash__ must return hash((self._amount, self._currency)) so equal
#       Money objects have the same hash and work in sets/dicts.

from decimal import Decimal


class CurrencyMismatchError(Exception):
    # Raised when trying to add, subtract, or compare different currencies
    pass


class Money:
    def __init__(self, amount: Decimal, currency: str) -> None:
        # Store exact 2-decimal Decimal and uppercase currency code
        self._amount = amount.quantize(Decimal("0.01"))
        self._currency = currency.upper()

    @property
    def amount(self) -> Decimal:
        return self._amount

    @property
    def currency(self) -> str:
        return self._currency

    def _check_currency(self, other: "Money", action: str) -> None:
        if self._currency != other._currency:
            raise CurrencyMismatchError(
                f"cannot {action} {self._currency} to {other._currency}"
            )

    def __add__(self, other: "Money") -> "Money":
        self._check_currency(other, "add")
        return Money(self._amount + other._amount, self._currency)

    def __sub__(self, other: "Money") -> "Money":
        self._check_currency(other, "subtract")
        return Money(self._amount - other._amount, self._currency)

    def __mul__(self, factor: int) -> "Money":
        if not isinstance(factor, int) or isinstance(factor, bool):
            return NotImplemented
        return Money(self._amount * factor, self._currency)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self._amount == other._amount and self._currency == other._currency

    def __lt__(self, other: "Money") -> bool:
        self._check_currency(other, "compare")
        return self._amount < other._amount

    def __hash__(self) -> int:
        # Makes immutable Money usable in sets and as dictionary keys
        return hash((self._amount, self._currency))

    def __repr__(self) -> str:
        return f"Money({self._amount}, {self._currency!r})"


# Sample run from the problem statement
if __name__ == "__main__":
    a = Money(Decimal("100.00"), "INR")
    b = Money(Decimal("50.50"), "INR")
    print(a + b)
    print(a * 3)
    print(sorted([a, b]))

    try:
        _ = Money(Decimal(1), "USD") + a
    except CurrencyMismatchError as error:
        print(f"CurrencyMismatchError: {error}")
