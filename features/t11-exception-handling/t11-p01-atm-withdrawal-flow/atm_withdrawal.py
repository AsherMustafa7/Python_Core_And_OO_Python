# Problem 11.1 - ATM Withdrawal Flow (Easy)
#
# What we have to do:
#     An ATM must never crash when a customer types letters instead of a
#     number or asks for more money than their current balance.
#
#     Write atm_withdraw(balance, user_input) using try / except / else:
#         - handle non-numeric input with a friendly message
#         - handle insufficient funds with a friendly message
#         - dispense cash and report the remaining balance on success
#
#     Sample Input :
#         atm_withdraw(2000, "500")
#         atm_withdraw(2000, "abc")
#         atm_withdraw(2000, "2500")
#     Sample Output:
#         Dispensed 500. Balance: 1500
#         Please enter a valid number
#         Insufficient funds. Balance: 2000
#
# Hint:
#     - Put ONLY the risky int(user_input) conversion inside the try block.
#     - Catch ValueError specifically (never use a bare "except:").
#     - Put the balance check and withdrawal inside the "else:" block so
#       it only runs when int(user_input) succeeded.


def atm_withdraw(balance: int, user_input: str) -> str:
    try:
        # Try converting the customer's text input into an integer amount
        amount = int(user_input)
    except ValueError:
        return "Please enter a valid number"
    else:
        if amount <= 0:
            return "Please enter a positive amount"
        if amount > balance:
            return f"Insufficient funds. Balance: {balance}"
        new_balance = balance - amount
        return f"Dispensed {amount}. Balance: {new_balance}"


# Sample runs from the problem statement
if __name__ == "__main__":
    print(atm_withdraw(2000, "500"))
    print(atm_withdraw(2000, "abc"))
    print(atm_withdraw(2000, "2500"))
