# Problem 7.3 - Shopping Cart with Shared Tax Configuration (Intermediate)
#
# What we have to do:
#     A retailer applies one GST rate (18%) to all carts. If the rate
#     changes, it should be updated in ONE place (a class attribute).
#
#     Create class Cart with:
#         - class attribute TAX_RATE = 0.18
#         - instance list of items
#         - add_item(name, price, qty)
#         - @classmethod from_items(items) factory constructor
#         - @staticmethod format_money(value) helper
#         - @property subtotal, tax, and total
#
#     Sample Input :
#         cart = Cart.from_items([("Pen", 10, 5), ("Notebook", 50, 2)])
#         print(cart.subtotal, cart.tax, cart.total)
#     Sample Output:
#         150 27.0 177.0
#
# Hint:
#     - Class attributes live on the class itself and are shared by all
#       instances via self.TAX_RATE.
#     - @classmethod receives "cls" and builds a new Cart instance.
#     - @property lets you read cart.subtotal without parentheses ().


class Cart:
    # Shared GST rate across all shopping carts
    TAX_RATE: float = 0.18

    def __init__(self) -> None:
        # Each cart instance gets its own separate list of (name, price, qty)
        self.items: list[tuple[str, int, int]] = []

    def add_item(self, name: str, price: int, qty: int) -> None:
        if price < 0 or qty <= 0:
            raise ValueError("price must be >= 0 and qty must be > 0")
        self.items.append((name, price, qty))

    @classmethod
    def from_items(cls, items: list[tuple[str, int, int]]) -> "Cart":
        # Factory method that creates a Cart and adds all initial items
        cart = cls()
        for name, price, qty in items:
            cart.add_item(name, price, qty)
        return cart

    @staticmethod
    def format_money(value: float) -> str:
        # Pure helper that does not need self or cls
        return f"Rs. {value:.2f}"

    @property
    def subtotal(self) -> int:
        total = 0
        for _name, price, qty in self.items:
            total += price * qty
        return total

    @property
    def tax(self) -> float:
        return round(self.subtotal * self.TAX_RATE, 2)

    @property
    def total(self) -> float:
        return round(self.subtotal + self.tax, 2)


# Sample run from the problem statement
if __name__ == "__main__":
    cart = Cart.from_items([("Pen", 10, 5), ("Notebook", 50, 2)])
    print(cart.subtotal, cart.tax, cart.total)
