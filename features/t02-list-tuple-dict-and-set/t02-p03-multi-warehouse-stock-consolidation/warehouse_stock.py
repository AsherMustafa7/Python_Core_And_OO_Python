# Problem 2.3 - Multi-Warehouse Stock Consolidation (Intermediate)
#
# What we have to do:
#     A retailer keeps stock counts for each SKU (product code) in two
#     warehouses. They need one combined view of the stock and an alert
#     listing the products that need to be reordered.
#
#     - Merge the two dicts by adding the quantities of the same SKU.
#     - Return the SKUs whose total is at or below the reorder level,
#       sorted in order.
#
#     Sample Input : wh_a = {"SKU1": 10, "SKU2": 0, "SKU3": 5}
#                    wh_b = {"SKU1": 4, "SKU3": 2, "SKU4": 9}
#                    reorder_level = 7
#     Sample Output: merged = {'SKU1': 14, 'SKU2': 0, 'SKU3': 7, 'SKU4': 9}
#                    low_stock = ['SKU2', 'SKU3']
#
# Hint:
#     - Start with a copy of the first warehouse.
#     - For each SKU in the second warehouse, use
#           merged.get(sku, 0)
#       which gives 0 when the SKU is not in the dict yet, then add to it.
#     - Loop over the merged dict and collect SKUs with quantity <= level.
#     - Use sort() to put the SKUs in order.


def merge_stock(wh_a: dict[str, int], wh_b: dict[str, int]) -> dict[str, int]:
    # Start with all the stock from warehouse A
    merged: dict[str, int] = {}
    for sku, quantity in wh_a.items():
        merged[sku] = quantity

    # Add the stock from warehouse B
    # get(sku, 0) returns 0 if the SKU only exists in warehouse B
    for sku, quantity in wh_b.items():
        merged[sku] = merged.get(sku, 0) + quantity

    return merged


def find_low_stock(stock: dict[str, int], reorder_level: int) -> list[str]:
    low_stock: list[str] = []

    # Pick every SKU that is at or below the reorder level
    for sku, quantity in stock.items():
        if quantity <= reorder_level:
            low_stock.append(sku)

    # Sort the SKUs so the report is always in the same order
    low_stock.sort()
    return low_stock


# Sample run from the problem statement
wh_a = {"SKU1": 10, "SKU2": 0, "SKU3": 5}
wh_b = {"SKU1": 4, "SKU3": 2, "SKU4": 9}
reorder_level = 7

merged = merge_stock(wh_a, wh_b)
low_stock = find_low_stock(merged, reorder_level)

print(f"merged = {merged}")
print(f"low_stock = {low_stock}")
