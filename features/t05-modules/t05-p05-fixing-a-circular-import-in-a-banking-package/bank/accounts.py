# Fix (a): accounts.py imports shared types from bank.types (no cycle).

from .types import Account, Transaction


def apply_transaction(account: Account, txn: Transaction) -> Account:
    # Return a new balance on the account after applying the transaction
    account.balance += txn.amount
    return account
