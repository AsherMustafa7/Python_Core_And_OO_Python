# Problem 10.3 - Order with Validated Line Items (Intermediate)
#
# What we have to do:
#     An order service must reject impossible data (like qty <= 0 or a
#     negative unit price) the moment a LineItem is created.
#
#     Create dataclasses LineItem(sku, qty, unit_price) and
#     Order(order_id, items):
#         - LineItem.__post_init__ validates qty > 0 and unit_price >= 0
#         - Order.total is a computed property returning the order total
#
#     Sample Input :
#         Order("O1", [LineItem("P1", 2, 499.0), LineItem("P2", 1, 150.0)]).total
#         Order("O2", [LineItem("P2", 0, 150.0)])
#     Sample Output:
#         1148.0
#         ValueError: qty must be positive for sku P2
#
# Hint:
#     - __post_init__ runs automatically right after the generated __init__.
#     - Raising ValueError there guarantees invalid LineItems can never exist.

from dataclasses import dataclass


@dataclass
class LineItem:
    sku: str
    qty: int
    unit_price: float

    def __post_init__(self) -> None:
        if self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")
        if self.unit_price < 0:
            raise ValueError(f"unit_price cannot be negative for sku {self.sku}")


@dataclass
class Order:
    order_id: str
    items: list[LineItem]

    @property
    def total(self) -> float:
        total_amount = 0.0
        for item in self.items:
            total_amount += item.qty * item.unit_price
        return round(total_amount, 2)


# Sample runs from the problem statement
if __name__ == "__main__":
    order1 = Order("O1", [LineItem("P1", 2, 499.0), LineItem("P2", 1, 150.0)])
    print(order1.total)

    try:
        _ = Order("O2", [LineItem("P2", 0, 150.0)])
    except ValueError as error:
        print(f"ValueError: {error}")
