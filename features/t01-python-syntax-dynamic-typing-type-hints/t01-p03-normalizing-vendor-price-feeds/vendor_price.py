# Problem 1.3 - Normalizing Vendor Price Feeds (Intermediate)
#
# What we have to do:
#     A marketplace receives prices from many vendors in different formats.
#     One sends integers, one sends floats, one sends strings with commas and
#     spaces, and some send nothing at all (None).
#
#     Write normalize_price(value) that:
#         - returns a Decimal with exactly 2 decimal places
#         - removes spaces and commas from string values
#         - returns None when the value is None
#         - raises TypeError for any other type (for example a list)
#
#     Sample Input : [499, 499.5, "1,299.00", " 79 ", None]
#     Sample Output: [Decimal('499.00'), Decimal('499.50'), Decimal('1299.00'),
#                     Decimal('79.00'), None]
#
# Hint:
#     - Check for None first and return early.
#     - Use isinstance() to find out what type of value arrived.
#     - For strings, use strip() to remove spaces and replace(",", "")
#       to remove commas.
#     - Convert to Decimal through str(), so a float like 0.1 does not bring
#       its binary rounding error into the Decimal.
#     - Use quantize(Decimal("0.01")) to keep exactly 2 decimal places.

from decimal import Decimal


# Note: a float type hint also accepts int values, so we only write float
def normalize_price(value: float | str | None) -> Decimal | None:
    # A missing price stays missing
    if value is None:
        return None

    # Anything other than int, float or str is not a valid price
    if not isinstance(value, (int, float, str)):
        raise TypeError(f"Invalid type for price: {type(value).__name__}")

    # Clean up strings: remove spaces on both sides and remove commas
    if isinstance(value, str):
        value = value.strip()
        value = value.replace(",", "")

    # Convert to Decimal through str() to avoid float precision problems
    # (for example 0.1 + 0.2 gives 0.30000000000000004 with floats)
    price = Decimal(str(value))

    # Keep exactly 2 decimal places, like money
    return price.quantize(Decimal("0.01"))


# The list can hold ints, floats, strings or None, so we tell mypy that
prices: list[float | str | None] = [499, 499.5, "1,299.00", " 79 ", None]

# Normalize every price one by one and store the results
normalized_prices: list[Decimal | None] = []
for price in prices:
    normalized_prices.append(normalize_price(price))

print(normalized_prices)
