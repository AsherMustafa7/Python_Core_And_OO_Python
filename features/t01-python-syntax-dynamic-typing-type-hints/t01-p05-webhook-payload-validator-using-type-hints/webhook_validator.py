"""
Problem 1.5 - Webhook Payload Validator Using Type Hints (Hard)

What we have to do:
    A payment provider sends JSON webhooks. Wrong field types once caused
    duplicate refunds at a company. The team wants the validation rules to
    come directly from a TypedDict, so the schema lives in ONE place.

    1. Define PaymentEvent(TypedDict) with:
           event_id : str
           amount   : int
           currency : Literal["INR", "USD"]
           metadata : dict[str, str]   (optional field)
    2. Write validate(payload, schema) -> list[str] that reads the type hints
       of the schema and returns EVERY error found (not just the first one).

    Sample Input : {"event_id": 123, "amount": "500", "currency": "EUR"}
    Sample Output: ['event_id: expected str, got int',
                    'amount: expected int, got str',
                    'currency: expected one of INR, USD, got EUR']

Hint:
    - typing.get_type_hints(PaymentEvent) gives a dict of
      {field_name: expected_type}.
    - typing.get_origin(hint) tells you the "outer" type:
          get_origin(Literal["INR", "USD"]) -> Literal
          get_origin(dict[str, str])        -> dict
          get_origin(str)                   -> None (a plain type)
    - typing.get_args(hint) gives the "inner" parts:
          get_args(Literal["INR", "USD"]) -> ("INR", "USD")
          get_args(dict[str, str])        -> (str, str)
    - A TypedDict class has __required_keys__ which tells which fields
      must be present. Use NotRequired[...] to mark a field optional.
    - Collect errors in a list instead of stopping at the first problem.
"""

from typing import Literal, NotRequired, TypedDict, get_args, get_origin, get_type_hints


class PaymentEvent(TypedDict):
    """Schema of a payment webhook sent by the payment provider."""

    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]


def check_plain_type(field_name: str, value: object, expected: type) -> list[str]:
    """Check a value against a plain type such as str or int."""
    errors: list[str] = []
    # We use an exact type check so that True / False are not accepted as int
    if type(value) is not expected:
        errors.append(
            f"{field_name}: expected {expected.__name__}, got {type(value).__name__}"
        )
    return errors


def check_literal(
    field_name: str, value: object, allowed: tuple[object, ...]
) -> list[str]:
    """Check that a value is one of the allowed Literal values."""
    errors: list[str] = []
    if value not in allowed:
        # Build a readable text like "INR, USD"
        allowed_names: list[str] = []
        for option in allowed:
            allowed_names.append(str(option))
        allowed_text = ", ".join(allowed_names)
        errors.append(f"{field_name}: expected one of {allowed_text}, got {value}")
    return errors


def check_dict(
    field_name: str, value: object, key_type: type, value_type: type
) -> list[str]:
    """Check that a value is a dict whose keys and values have the right types."""
    errors: list[str] = []

    # First, the value itself must be a dictionary
    if not isinstance(value, dict):
        errors.append(f"{field_name}: expected dict, got {type(value).__name__}")
        return errors

    # Then check every key and every value inside the dictionary
    for key, item in value.items():
        if type(key) is not key_type:
            errors.append(
                f"{field_name}: key {key!r} expected {key_type.__name__}, "
                f"got {type(key).__name__}"
            )
        if type(item) is not value_type:
            errors.append(
                f"{field_name}[{key!r}]: expected {value_type.__name__}, "
                f"got {type(item).__name__}"
            )
    return errors


def validate(payload: dict[str, object], schema: type) -> list[str]:
    """Validate a payload against a TypedDict schema and return all errors."""
    errors: list[str] = []

    # Read the expected type of every field from the TypedDict
    hints = get_type_hints(schema)

    # Fields that must always be present (NotRequired fields are excluded)
    required_keys: frozenset[str] = getattr(schema, "__required_keys__", frozenset())

    for field_name, expected in hints.items():
        # Missing field: only an error if the field is required
        if field_name not in payload:
            if field_name in required_keys:
                errors.append(f"{field_name}: missing required field")
            continue

        value = payload[field_name]
        origin = get_origin(expected)

        if origin is Literal:
            # Literal["INR", "USD"] -> value must be one of the listed options
            errors.extend(check_literal(field_name, value, get_args(expected)))
        elif origin is dict:
            # dict[str, str] -> check the dict and its keys / values
            key_type, value_type = get_args(expected)
            errors.extend(check_dict(field_name, value, key_type, value_type))
        else:
            # A plain type like str or int
            errors.extend(check_plain_type(field_name, value, expected))

    # Report any field that is not part of the schema at all
    for field_name in payload:
        if field_name not in hints:
            errors.append(f"{field_name}: unexpected field")

    return errors


# Sample run from the problem statement
bad_payload: dict[str, object] = {"event_id": 123, "amount": "500", "currency": "EUR"}
print(validate(bad_payload, PaymentEvent))

# A fully valid payload (including the optional metadata) gives no errors
good_payload: dict[str, object] = {
    "event_id": "evt_1001",
    "amount": 500,
    "currency": "INR",
    "metadata": {"order_id": "ORD-42"},
}
print(validate(good_payload, PaymentEvent))

# Missing fields, wrong metadata and an extra field are all reported together
messy_payload: dict[str, object] = {
    "amount": True,
    "metadata": {"order_id": 42},
    "refund": "yes",
}
print(validate(messy_payload, PaymentEvent))
