# Problem 7.1 - Savings Account Basics (Easy)
#
# What we have to do:
#     A retail bank's mobile app needs an Account class that tracks an
#     owner's balance and refuses invalid deposits, non-positive
#     withdrawals, or overdrafts.
#
#     Create class Account with:
#         - owner and balance attributes
#         - deposit(amount)  -> adds money (rejects amount <= 0)
#         - withdraw(amount) -> subtracts money (rejects amount <= 0 or
#                               amount > balance with ValueError)
#
#     Sample Input :
#         acc = Account("Asha", 1000)
#         acc.deposit(500)
#         acc.withdraw(200)
#         print(acc.balance)
#         acc.withdraw(5000)
#     Sample Output:
#         1300
#         ValueError: Insufficient balance
#
# Hint:
#     - Validate inputs inside __init__, deposit, and withdraw so the
#       account balance can never enter a broken state.


class Account:
    def __init__(self, owner: str, balance: int = 0) -> None:
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: int) -> None:
        # Reject zero or negative deposits
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount: int) -> None:
        # Reject zero or negative withdrawals
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        # Refuse overdrafts
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount


# Sample run from the problem statement
if __name__ == "__main__":
    acc = Account("Asha", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.balance)

    try:
        acc.withdraw(5000)
    except ValueError as error:
        print(f"ValueError: {error}")
