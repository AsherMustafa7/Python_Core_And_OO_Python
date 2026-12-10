# Problem 8.2 - Payroll for Engineers and Managers (Intermediate)
#
# What we have to do:
#     Payroll computes monthly pay differently for engineers (performance
#     bonus percentage) and managers (Rs. 2,000 allowance per direct
#     report), while sharing common employee data.
#
#     Create:
#         - Employee(name, base_salary) with monthly_pay()
#         - Engineer(name, base_salary, bonus_pct) using super()
#         - Manager(name, base_salary, team_size) using super()
#
#     Sample Input : Engineer("Asha", 80000, bonus_pct=10).monthly_pay()
#                    Manager("Ravi", 100000, team_size=5).monthly_pay()
#     Sample Output: 88000.0
#                    110000
#
# Hint:
#     - Always call super().__init__(name, base_salary) instead of
#       repeating self.name and self.base_salary assignments.
#     - Extend super().monthly_pay() in each subclass.


class Employee:
    def __init__(self, name: str, base_salary: int) -> None:
        self.name = name
        self.base_salary = base_salary

    def monthly_pay(self) -> float | int:
        return self.base_salary


class Engineer(Employee):
    def __init__(self, name: str, base_salary: int, bonus_pct: float) -> None:
        super().__init__(name, base_salary)
        self.bonus_pct = bonus_pct

    def monthly_pay(self) -> float:
        base = super().monthly_pay()
        return base + (base * self.bonus_pct / 100)


class Manager(Employee):
    ALLOWANCE_PER_REPORT: int = 2000

    def __init__(self, name: str, base_salary: int, team_size: int) -> None:
        super().__init__(name, base_salary)
        self.team_size = team_size

    def monthly_pay(self) -> int:
        base = int(super().monthly_pay())
        return base + (self.team_size * self.ALLOWANCE_PER_REPORT)


# Sample runs from the problem statement
if __name__ == "__main__":
    print(Engineer("Asha", 80000, bonus_pct=10).monthly_pay())
    print(Manager("Ravi", 100000, team_size=5).monthly_pay())
