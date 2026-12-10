# Problem 10.2 - Patient Record with Safe Defaults (Easy)
#
# What we have to do:
#     A clinic app once leaked one patient's allergies onto another
#     patient's chart because a plain list was shared as a default value.
#
#     Create dataclass Patient(name, age, allergies) where allergies
#     defaults to a brand-new empty list using field(default_factory=list).
#     Prove that two patients do NOT share the same list.
#
#     Sample Input :
#         p1 = Patient("Asha", 34)
#         p1.allergies.append("penicillin")
#         p2 = Patient("Ravi", 41)
#         print(p1)
#         print(p2.allergies)
#     Sample Output:
#         Patient(name='Asha', age=34, allergies=['penicillin'])
#         []
#
# Hint:
#     - Python dataclasses refuse "allergies: list[str] = []" on purpose
#       to save you from the shared-mutable-default bug.
#     - field(default_factory=list) calls list() fresh for every new Patient.

from dataclasses import dataclass, field


@dataclass
class Patient:
    name: str
    age: int
    # Each Patient instance gets its own fresh list
    allergies: list[str] = field(default_factory=list)


# Sample run from the problem statement
if __name__ == "__main__":
    p1 = Patient("Asha", 34)
    p1.allergies.append("penicillin")

    p2 = Patient("Ravi", 41)

    print(p1)
    print(p2.allergies)
