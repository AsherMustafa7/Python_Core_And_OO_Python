# Problem 3.2 - Department-wise Salary Revision (Easy)
#
# What we have to do:
#     HR has approved a 10 percent raise, but only for the Engineering
#     ("Eng") department.
#
#     Use a dict comprehension to build a mapping of
#         employee name -> revised salary (rounded to whole rupees)
#     for Engineering employees only.
#
#     Sample Input : {"Asha":  {"dept": "Eng", "salary": 80000},
#                     "Ravi":  {"dept": "HR",  "salary": 50000},
#                     "Meena": {"dept": "Eng", "salary": 90000}}
#     Sample Output: {'Asha': 88000, 'Meena': 99000}
#
# Hint:
#     - A dict comprehension looks like:
#           { key: value   for key, item in data.items()   if condition }
#     - The key is the employee name.
#     - The value is round(salary * 1.10), a 10 percent raise.
#     - The condition keeps only employees whose dept is "Eng".

from typing import TypedDict

# A 10 percent raise means the new salary is 110 percent of the old one
RAISE_MULTIPLIER = 1.10


# The details stored for each employee
class Employee(TypedDict):
    dept: str
    salary: int


def revise_salaries(employees: dict[str, Employee], dept: str) -> dict[str, int]:
    # The same logic written as a normal loop would be:
    #     revised = {}
    #     for name, info in employees.items():
    #         if info["dept"] == dept:
    #             revised[name] = round(info["salary"] * RAISE_MULTIPLIER)
    #
    # The dict comprehension below does exactly that
    revised = {
        name: round(info["salary"] * RAISE_MULTIPLIER)
        for name, info in employees.items()
        if info["dept"] == dept
    }
    return revised


# Sample run from the problem statement
employees: dict[str, Employee] = {
    "Asha": {"dept": "Eng", "salary": 80000},
    "Ravi": {"dept": "HR", "salary": 50000},
    "Meena": {"dept": "Eng", "salary": 90000},
}

print(revise_salaries(employees, "Eng"))
