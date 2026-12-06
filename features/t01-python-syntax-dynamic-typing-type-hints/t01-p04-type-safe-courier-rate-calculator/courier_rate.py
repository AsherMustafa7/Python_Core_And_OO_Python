"""
Problem 1.4 - Type-Safe Courier Rate Calculator (Intermediate)

What we have to do:
    A logistics company had an outage because a developer passed 'overnight'
    as a service type, and that service did not exist. We must write a
    shipping cost function whose parameters are strictly typed so that mypy
    catches such mistakes BEFORE the code is deployed.

    Implement:
        ship_cost(service, weight_kg, zone, insured=False) -> Decimal

    Rates:
        - standard : base 40 + 12 per kg
        - express  : base 90 + 20 per kg
        - national zone multiplies the cost by 1.5
        - insurance adds 2 percent on top

    Sample Input : ship_cost("express", 2.5, "national", insured=True)
    Sample Output: Decimal('214.20')
    Calculation  : (90 + 2.5 x 20) = 140, x 1.5 = 210, plus 2 percent = 214.20

Hint:
    - Use typing.Literal so only the exact strings "standard" / "express"
      and "local" / "national" are allowed. mypy will reject anything else.
    - Use Decimal (not float) for money, and convert floats through str()
      so the binary float approximation does not leak into the Decimal.
    - Use quantize(Decimal("0.01")) to round the final answer to 2 places.
"""

from decimal import ROUND_HALF_UP, Decimal
from typing import Literal

# Type aliases: only these exact string values are allowed by mypy
ServiceType = Literal["standard", "express"]
ZoneType = Literal["local", "national"]


def ship_cost(
    service: ServiceType,
    weight_kg: float,
    zone: ZoneType,
    insured: bool = False,
) -> Decimal:
    """Return the shipping cost in rupees, rounded to 2 decimal places."""
    # Weight cannot be zero or negative for a real parcel
    if weight_kg <= 0:
        raise ValueError("weight_kg must be greater than 0")

    # Convert the float weight to Decimal through str() to keep it exact
    weight = Decimal(str(weight_kg))

    # Pick the base charge and per kg rate depending on the service
    if service == "standard":
        base_charge = Decimal(40)
        per_kg_rate = Decimal(12)
    elif service == "express":
        base_charge = Decimal(90)
        per_kg_rate = Decimal(20)
    else:
        # mypy knows this can never happen, but we still guard at runtime
        raise ValueError(f"Unknown service: {service}")

    # Basic cost = base charge + weight x per kg rate
    cost = base_charge + weight * per_kg_rate

    # National deliveries cost 1.5 times more
    if zone == "national":
        cost = cost * Decimal("1.5")

    # Insurance adds 2 percent of the cost
    if insured:
        cost = cost + cost * Decimal("0.02")

    # Round the money value to exactly 2 decimal places
    return cost.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


# Sample run from the problem statement
result = ship_cost("express", 2.5, "national", insured=True)
print(repr(result))

# A few more examples to see the other branches
print(repr(ship_cost("standard", 1.0, "local")))
print(repr(ship_cost("standard", 3.0, "national")))

# Uncomment the line below and run mypy - it will reject 'overnight'
# because it is not one of the allowed Literal values.
# ship_cost("overnight", 2.5, "national")
