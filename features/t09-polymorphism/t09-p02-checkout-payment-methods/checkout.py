# Problem 9.2 - Checkout with Card, UPI and Wallet (Intermediate)
#
# What we have to do:
#     A checkout page supports several payment methods, each with its own
#     fee and rules. Adding a new payment method must NOT require changing
#     the checkout() function (Open-Closed Principle).
#
#     Implement (WITHOUT a shared base class — pure duck typing):
#         - CardPayment(last4)    -> 2% fee
#         - UpiPayment(upi_id)    -> no fee
#         - WalletPayment(balance)-> deducts from wallet balance
#     Each has pay(amount) -> str.
#     Write checkout(methods, amount) -> list[str].
#
#     Sample Input :
#         methods = [CardPayment("1234"), UpiPayment("asha@upi"), WalletPayment(balance=700)]
#         checkout(methods, 500)
#     Sample Output:
#         ['Card ****1234 charged 500.00 (fee 10.00)',
#          'UPI asha@upi paid 500.00 (fee 0.00)',
#          'Wallet debited 500.00 (balance left 200.00)']
#
# Hint:
#     - Duck typing means: if an object has a pay(amount) method, checkout()
#       can use it — no inheritance needed.
#     - typing.Protocol lets mypy check duck typing statically.

from typing import Protocol


class PaymentMethod(Protocol):
    # Any object with a pay(amount) -> str method matches this Protocol
    def pay(self, amount: float) -> str: ...


class CardPayment:
    FEE_RATE: float = 0.02

    def __init__(self, last4: str) -> None:
        self.last4 = last4

    def pay(self, amount: float) -> str:
        fee = amount * self.FEE_RATE
        return f"Card ****{self.last4} charged {amount:.2f} (fee {fee:.2f})"


class UpiPayment:
    def __init__(self, upi_id: str) -> None:
        self.upi_id = upi_id

    def pay(self, amount: float) -> str:
        return f"UPI {self.upi_id} paid {amount:.2f} (fee 0.00)"


class WalletPayment:
    def __init__(self, balance: float) -> None:
        self.balance = balance

    def pay(self, amount: float) -> str:
        if amount > self.balance:
            raise ValueError("Insufficient wallet balance")
        self.balance -= amount
        return f"Wallet debited {amount:.2f} (balance left {self.balance:.2f})"


def checkout(methods: list[PaymentMethod], amount: float) -> list[str]:
    # Duck typing: simply call .pay(amount) on every payment method
    receipts: list[str] = []
    for method in methods:
        receipts.append(method.pay(amount))
    return receipts


# Sample run from the problem statement
if __name__ == "__main__":
    methods: list[PaymentMethod] = [
        CardPayment("1234"),
        UpiPayment("asha@upi"),
        WalletPayment(balance=700),
    ]
    print(checkout(methods, 500))
