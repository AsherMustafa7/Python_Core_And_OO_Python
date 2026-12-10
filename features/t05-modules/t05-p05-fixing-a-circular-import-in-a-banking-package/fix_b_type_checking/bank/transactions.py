# Fix (b): transactions.py imports Account ONLY during static type checking.

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    # mypy reads this import, but Python skips it at runtime
    from .accounts import Account


class Transaction:
    def __init__(self, account_id: str, amount: int) -> None:
        self.account_id = account_id
        self.amount = amount

    # String annotation "Account" avoids evaluating the name at runtime
    def describe(self, account: "Account") -> str:
        return f"{account.owner}: {self.amount}"
