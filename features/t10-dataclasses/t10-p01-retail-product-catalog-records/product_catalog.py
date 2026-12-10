# Problem 10.1 - Retail Product Catalog Records (Easy)
#
# What we have to do:
#     A retail catalog stores thousands of product records that must never
#     be modified after loading and must be sortable by price.
#
#     Create @dataclass(frozen=True) Product(sku, name, price):
#         - sort a list of products by price
#         - show that assigning to a field raises FrozenInstanceError
#
#     Sample Input :
#         items = [Product("P3", "Mouse", 499), Product("P1", "Keyboard", 1299),
#                  Product("P2", "Cable", 99)]
#     Sample Output:
#         ['Cable', 'Mouse', 'Keyboard']
#         FrozenInstanceError: cannot assign to field 'price'
#
# Hint:
#     - Setting frozen=True makes a dataclass immutable so Python raises
#       FrozenInstanceError if any code tries to reassign a field.

from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: int


def get_price(product: Product) -> int:
    # Helper key function for sorting products by price
    return product.price


# Sample run from the problem statement
if __name__ == "__main__":
    items = [
        Product("P3", "Mouse", 499),
        Product("P1", "Keyboard", 1299),
        Product("P2", "Cable", 99),
    ]

    sorted_items = sorted(items, key=get_price)
    sorted_names: list[str] = []
    for item in sorted_items:
        sorted_names.append(item.name)
    print(sorted_names)

    # Deliberately try modifying a frozen dataclass field to show the error
    try:
        items[0].price = 1  # type: ignore[misc]
    except FrozenInstanceError as error:
        print(f"FrozenInstanceError: {error}")
