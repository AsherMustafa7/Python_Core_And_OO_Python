# Problem 7.2 - Employee Directory Record (Easy)
#
# What we have to do:
#     An HR directory prints employees in user-facing lists and developer
#     debug logs.
#
#     Create class Employee(emp_id, name, dept, salary) with:
#         - __str__  -> friendly output for humans: "Asha (101) - Engineering"
#         - __repr__ -> unambiguous output for developers:
#                       "Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)"
#
#     Sample Input :
#         e = Employee(101, "Asha", "Engineering", 80000)
#         print(e)
#         print(repr(e))
#     Sample Output:
#         Asha (101) - Engineering
#         Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
#
# Hint:
#     - print(e) calls __str__().
#     - repr(e) (and printing a list of employees) calls __repr__().
#     - Use !r inside f-strings in __repr__ so strings keep their quotes.


class Employee:
    def __init__(self, emp_id: int, name: str, dept: str, salary: int) -> None:
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary

    def __str__(self) -> str:
        # Clean, human-readable format for users
        return f"{self.name} ({self.emp_id}) - {self.dept}"

    def __repr__(self) -> str:
        # Detailed, unambiguous format for debugging and logs
        return (
            f"Employee(emp_id={self.emp_id!r}, name={self.name!r}, "
            f"dept={self.dept!r}, salary={self.salary!r})"
        )


# Sample run from the problem statement
if __name__ == "__main__":
    e = Employee(101, "Asha", "Engineering", 80000)
    print(e)
    print(repr(e))
