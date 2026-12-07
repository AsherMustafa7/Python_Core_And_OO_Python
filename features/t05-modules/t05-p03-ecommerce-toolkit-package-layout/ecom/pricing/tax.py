# Tax calculation helpers inside ecom.pricing.

DEFAULT_GST_RATE = 0.18


def gst(amount: float, gst_rate: float = DEFAULT_GST_RATE) -> float:
    # Calculate GST on the given amount, rounded to 2 decimal places
    return round(amount * gst_rate, 2)
