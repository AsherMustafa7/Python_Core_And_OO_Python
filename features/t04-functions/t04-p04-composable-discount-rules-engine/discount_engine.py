# Problem 4.4 - Composable Discount Rules Engine (Intermediate)
#
# What we have to do:
#     Marketing changes discount campaigns every week. Instead of adding a
#     new if/elif branch for every campaign, we build small reusable rule
#     functions that can be combined in any order.
#
#     Create three rule factory functions (each returns a function):
#         - percent_off(pct)  -> reduces price by pct percent
#         - flat_off(amount)  -> subtracts a fixed amount from price
#         - min_price(floor)  -> ensures price never drops below floor
#
#     Write apply_discounts(price, rules) that applies each rule in order.
#
#     Sample Input :
#         apply_discounts(2000.0, [percent_off(10), flat_off(100), min_price(500)])
#         apply_discounts(550.0,  [percent_off(10), flat_off(100), min_price(500)])
#     Sample Output:
#         1700.0
#         500.0
#
# Hint:
#     - In Python, functions are "first-class": a function can create and
#       return another function, and functions can be stored in a list.
#     - The inner function remembers the outer parameter (pct, amount, or
#       floor). This is called a closure.
#     - apply_discounts simply loops over the list of rules and passes the
#       current price into each rule function one after another.

from collections.abc import Callable

# A discount rule is any function that takes a price and returns a new price
DiscountRule = Callable[[float], float]


def percent_off(pct: float) -> DiscountRule:
    # Inner function remembers "pct" even after percent_off() finishes
    def apply(price: float) -> float:
        discount = price * (pct / 100)
        return price - discount

    return apply


def flat_off(amount: float) -> DiscountRule:
    # Inner function subtracts the fixed "amount" from the price
    def apply(price: float) -> float:
        return price - amount

    return apply


def min_price(floor: float) -> DiscountRule:
    # Inner function makes sure the price never goes below "floor"
    def apply(price: float) -> float:
        if price < floor:
            return float(floor)
        return price

    return apply


def apply_discounts(price: float, rules: list[DiscountRule]) -> float:
    # Start with the original price and pass it through each rule in order
    current_price = price
    for rule in rules:
        current_price = rule(current_price)
    return current_price


# Sample runs from the problem statement
campaign = [percent_off(10), flat_off(100), min_price(500)]

print(apply_discounts(2000.0, campaign))
print(apply_discounts(550.0, campaign))
