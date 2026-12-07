# Inventory stock helpers inside ecom.inventory.


def is_in_stock(quantity: int) -> bool:
    # An item is in stock when quantity is greater than zero
    return quantity > 0
