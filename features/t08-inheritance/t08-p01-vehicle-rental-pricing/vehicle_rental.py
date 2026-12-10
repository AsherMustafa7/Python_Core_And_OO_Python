# Problem 8.1 - Vehicle Rental Pricing (Easy)
#
# What we have to do:
#     A rental company rents cars and bikes. Cars require mandatory daily
#     insurance (Rs. 300/day), while bikes do not.
#
#     Create:
#         - Base class Vehicle(name, daily_rate) with rent_cost(days)
#         - Subclass Car (daily_rate=2000, adds 300/day insurance)
#         - Subclass Bike (daily_rate=500, no extra insurance)
#
#     Sample Input : Car("Swift").rent_cost(3)
#                    Bike("Splendor").rent_cost(3)
#     Sample Output: 6900
#                    1500
#
# Hint:
#     - Call super().__init__(...) in Car and Bike to reuse Vehicle's setup.
#     - Override rent_cost(days) in Car and call super().rent_cost(days)
#       to add the insurance charge on top of the base rental cost.


class Vehicle:
    def __init__(self, name: str, daily_rate: int) -> None:
        self.name = name
        self.daily_rate = daily_rate

    def rent_cost(self, days: int) -> int:
        if days <= 0:
            raise ValueError("days must be positive")
        return self.daily_rate * days


class Car(Vehicle):
    DAILY_RATE: int = 2000
    INSURANCE_PER_DAY: int = 300

    def __init__(self, name: str) -> None:
        super().__init__(name, self.DAILY_RATE)

    def rent_cost(self, days: int) -> int:
        # Reuse parent calculation and add mandatory daily insurance
        base_cost = super().rent_cost(days)
        return base_cost + (self.INSURANCE_PER_DAY * days)


class Bike(Vehicle):
    DAILY_RATE: int = 500

    def __init__(self, name: str) -> None:
        super().__init__(name, self.DAILY_RATE)


# Sample runs from the problem statement
if __name__ == "__main__":
    print(Car("Swift").rent_cost(3))
    print(Bike("Splendor").rent_cost(3))
