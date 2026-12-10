# Fix (a): transactions.py also imports shared types from bank.types (no cycle).

from .types import Account, Transaction


def create_deposit(account: Account, amount: int) -> Transaction:
    # Build a deposit Transaction for the given account
    return Transaction(account_id=account.account_id, amount=amount)
