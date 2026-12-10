# Fix (a): Shared data types live here so neither accounts nor transactions
# needs to import the other at module load time.

from dataclasses import dataclass


@dataclass
class Transaction:
    account_id: str
    amount: int


@dataclass
class Account:
    account_id: str
    owner: str
    balance: int
