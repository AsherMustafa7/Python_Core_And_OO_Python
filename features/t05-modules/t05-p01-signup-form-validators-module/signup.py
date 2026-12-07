# Problem 5.1 - Signup Form Validators Module (Easy)
#
# What we have to do:
#     Import is_valid_email and is_strong_password from our shared
#     validators module and return the combined signup validation result.
#
#     Sample Input : signup("asha@x.com", "Passw0rd!")
#                    signup("asha", "abc")
#     Sample Output: {'ok': True, 'errors': []}
#                    {'ok': False, 'errors': ['invalid_email', 'weak_password']}
#
# Hint:
#     - Use "from validators import ..." to reuse code from validators.py.
#     - Collect error codes in a list; if the list is empty, ok is True.

from validators import is_strong_password, is_valid_email


def signup(email: str, password: str) -> dict[str, object]:
    # Collect all validation errors found
    errors: list[str] = []

    if not is_valid_email(email):
        errors.append("invalid_email")

    if not is_strong_password(password):
        errors.append("weak_password")

    # Signup is ok only when there are zero errors
    return {"ok": len(errors) == 0, "errors": errors}


# Sample runs from the problem statement
if __name__ == "__main__":
    print(signup("asha@x.com", "Passw0rd!"))
    print(signup("asha", "abc"))
