# Problem 8.5 - Insurance Premium Engine with Template Method (Hard)
#
# What we have to do:
#     An insurer sells health and motor policies. Both follow the EXACT
#     same premium workflow:
#         final = base_premium() + risk_loading() - discounts()
#     while each individual step varies by product.
#
#     Create:
#         - Abstract Policy(ABC) with concrete premium() template method
#         - HealthPolicy(age, sum_insured, smoker):
#               base = 1% of sum_insured
#               age >= 40 adds 20% of base; smoker adds 30% of base
#         - MotorPolicy(idv, ncb_pct):
#               base = 3% of idv
#               discounts = ncb_pct% of base
#
#     Sample Input :
#         HealthPolicy(age=45, sum_insured=500000, smoker=True).premium()
#         MotorPolicy(idv=600000, ncb_pct=20).premium()
#     Sample Output:
#         7500.0
#         14400.0
#
# Hint:
#     - Put the fixed workflow in Policy.premium() and mark the variable
#       steps with @abstractmethod so every subclass must implement them.

from abc import ABC, abstractmethod


class Policy(ABC):
    def premium(self) -> float:
        # Template method: fixes the calculation order for every policy type
        base = self.base_premium()
        loading = self.risk_loading()
        discount = self.discounts()
        return round(base + loading - discount, 2)

    @abstractmethod
    def base_premium(self) -> float: ...

    @abstractmethod
    def risk_loading(self) -> float: ...

    @abstractmethod
    def discounts(self) -> float: ...


class HealthPolicy(Policy):
    def __init__(self, age: int, sum_insured: float, smoker: bool = False) -> None:
        self.age = age
        self.sum_insured = sum_insured
        self.smoker = smoker

    def base_premium(self) -> float:
        # Base is 1% of sum insured
        return self.sum_insured * 0.01

    def risk_loading(self) -> float:
        base = self.base_premium()
        loading = 0.0
        if self.age >= 40:
            loading += base * 0.20
        if self.smoker:
            loading += base * 0.30
        return loading

    def discounts(self) -> float:
        return 0.0


class MotorPolicy(Policy):
    def __init__(self, idv: float, ncb_pct: float = 0.0) -> None:
        self.idv = idv
        self.ncb_pct = ncb_pct

    def base_premium(self) -> float:
        # Base is 3% of Insured Declared Value (IDV)
        return self.idv * 0.03

    def risk_loading(self) -> float:
        return 0.0

    def discounts(self) -> float:
        # No-Claim Bonus (NCB) reduces the base premium by ncb_pct percent
        return self.base_premium() * (self.ncb_pct / 100)


# Sample runs from the problem statement
if __name__ == "__main__":
    print(HealthPolicy(age=45, sum_insured=500000, smoker=True).premium())
    print(MotorPolicy(idv=600000, ncb_pct=20).premium())
