# Discount calculation helpers inside ecom.pricing.


def apply_discount(amount: float, discount_pct: float = 0.0) -> float:
    # Reduce amount by discount_pct percent
    discount = amount * (discount_pct / 100)
    return round(amount - discount, 2)
