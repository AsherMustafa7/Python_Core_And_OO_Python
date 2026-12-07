# Fix (b): accounts.py imports Transaction ONLY during static type checking.

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    # mypy reads this import, but Python skips it at runtime
    from .transactions import Transaction


class Account:
    def __init__(self, account_id: str, owner: str, balance: int) -> None:
        self.account_id = account_id
        self.owner = owner
        self.balance = balance

    # String annotation "Transaction" avoids evaluating the name at runtime
    def apply(self, txn: "Transaction") -> int:
        self.balance += txn.amount
        return self.balance
