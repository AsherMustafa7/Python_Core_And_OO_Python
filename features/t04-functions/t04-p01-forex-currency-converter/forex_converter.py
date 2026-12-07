# Problem 4.1 - Forex Currency Converter (Easy)
#
# What we have to do:
#     A travel-booking site converts prices into the traveller's currency
#     and subtracts an optional service fee charged by the payment partner.
#
#     Write convert(amount, from_cur='USD', to_cur='INR', rates=None, *, fee_pct=0.0):
#         - use a default exchange rate table (USD to INR is 83.0)
#         - fee_pct MUST be a keyword-only argument (placed after *)
#         - return the final amount rounded to 2 decimal places
#
#     Sample Input : convert(100)
#                    convert(100, fee_pct=1.5)
#     Sample Output: 8300.00
#                    8175.50
#
# Hint:
#     - Put a * in the parameter list so every parameter after it must be
#       passed by name (for example fee_pct=1.5).
#     - Avoid using a mutable dict as a default argument. Use rates=None
#       and fall back to DEFAULT_RATES inside the function.
#     - First multiply amount by the exchange rate, then subtract the fee.

# Default exchange rates: (from_currency, to_currency) -> rate
DEFAULT_RATES: dict[tuple[str, str], float] = {
    ("USD", "INR"): 83.0,
    ("EUR", "INR"): 90.0,
    ("INR", "USD"): 1 / 83.0,
}


def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: dict[tuple[str, str], float] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
    # Amount and fee percentage cannot be negative
    if amount < 0:
        raise ValueError("amount cannot be negative")
    if fee_pct < 0:
        raise ValueError("fee_pct cannot be negative")

    # Use the default rate table if the caller did not pass one
    rate_table = DEFAULT_RATES if rates is None else rates

    # Converting a currency to itself always has a rate of 1.0
    if from_cur == to_cur:
        rate = 1.0
    else:
        pair = (from_cur, to_cur)
        if pair not in rate_table:
            raise ValueError(f"Exchange rate not found for {from_cur} to {to_cur}")
        rate = rate_table[pair]

    # Convert the amount first
    converted = amount * rate

    # Calculate and subtract the service fee
    fee = converted * (fee_pct / 100)
    final_amount = converted - fee

    # Round to 2 decimal places for currency display
    return round(final_amount, 2)


# Sample runs from the problem statement
print(f"{convert(100):.2f}")
print(f"{convert(100, fee_pct=1.5):.2f}")
