from decimal import Decimal


def normalize_price(value: float | str | None) -> Decimal | None:
    if value is None:
        return None
    if not isinstance(value, (int, float, str)):
        raise TypeError(f"Invalid type for price: {type(value)}")
    if isinstance(value, str):
        value = value.strip().replace(",", "")
    normalized_value = Decimal(str(value))
    #  we do that so that we can avoid floating point precision issues when we convert to Decimal
    #  we do that so that we can avoid floating point precision issues when we convert to Decimal

    return normalized_value.quantize(Decimal("0.00"))


prices: list[float | str | None] = [499, 499.5, "1,299.00", " 79 ", None]
# mypy will give error if we simply wrote prices= [499, 499.5, "1,299.00", " 79 ", None]
# do we have to tell it its a list like that.
normalized_prices = [normalize_price(p) for p in prices]


print(normalized_prices)
