# Problem 5.1 - Signup Form Validators Module (Easy)
#
# What we have to do:
#     Three web apps in a company each wrote their own email and password
#     checks, and each had different bugs. The team creates ONE shared
#     validators.py module so every app uses the exact same rules.
#
#     In validators.py:
#         - is_valid_email(text)     -> basic email check
#         - is_strong_password(text) -> at least 8 characters, one uppercase
#                                       letter, one digit, and one symbol
#
#     In signup.py:
#         - import both functions from validators
#         - return {"ok": True/False, "errors": [...]}
#
# Hint:
#     - Keep validation functions small and pure (return True or False).
#     - Loop through each character in the password and check isupper(),
#       isdigit(), and "not ch.isalnum()" for symbols.


def is_valid_email(text: str) -> bool:
    # Must contain "@" with something before it and a "." in the domain part
    if "@" not in text or " " in text:
        return False

    parts = text.split("@")
    # There must be exactly one "@"
    if len(parts) != 2:
        return False

    local_part = parts[0]
    domain_part = parts[1]

    if len(local_part) == 0 or "." not in domain_part:
        return False

    # Domain must not start or end with a dot
    return not (domain_part.startswith(".") or domain_part.endswith("."))


def is_strong_password(text: str) -> bool:
    # Password must be at least 8 characters long
    if len(text) < 8:
        return False

    has_upper = False
    has_digit = False
    has_symbol = False

    # Check every character one by one
    for ch in text:
        if ch.isupper():
            has_upper = True
        elif ch.isdigit():
            has_digit = True
        elif not ch.isalnum():
            has_symbol = True

    return has_upper and has_digit and has_symbol
