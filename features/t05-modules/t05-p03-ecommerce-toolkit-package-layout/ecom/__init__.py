# Problem 5.3 - E-Commerce Toolkit Package Layout (Intermediate)
#
# What we have to do:
#     Split a big e-commerce library into a clean package:
#         ecom/
#             __init__.py          -> exposes calculate_total at top level
#             pricing/
#                 __init__.py
#                 tax.py           -> gst(amount, gst_rate)
#                 discount.py      -> apply_discount(amount, discount_pct)
#             inventory/
#                 __init__.py
#                 stock.py         -> is_in_stock(qty)
#
#     Sample Input :
#         python -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
#         python -c "from ecom.pricing.tax import gst; print(gst(1000))"
#     Sample Output:
#         1180.0
#         180.0
#
# Hint:
#     - Inside a package, use relative imports like "from .pricing.tax import gst".
#     - Define __all__ in __init__.py to declare the package's public API.

from .pricing.discount import apply_discount
from .pricing.tax import gst

# Public API exposed when someone imports from "ecom"
__all__ = ["calculate_total"]


def calculate_total(
    prices: list[float],
    gst_rate: float = 0.18,
    discount_pct: float = 0.0,
) -> float:
    # Step 1: sum all item prices
    subtotal = sum(prices)

    # Step 2: apply discount if any
    discounted = apply_discount(subtotal, discount_pct)

    # Step 3: add GST on the discounted amount
    tax = gst(discounted, gst_rate)

    return round(discounted + tax, 2)
