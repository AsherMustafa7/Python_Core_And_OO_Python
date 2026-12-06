# Webhook Payload Validator Using Type Hints

## Problem Overview

A payment provider sends JSON webhooks to our system. At one company, wrong field types in these webhooks caused duplicate refunds. The team wants validation driven directly by a `TypedDict`, so that the schema is defined in exactly **one place** and the validator reads its rules from it.

The objective is to build a validator that inspects the type hints of a `TypedDict` at runtime and reports **every** error found in a payload, not just the first one.

## Requirements

Define the schema:

```python
class PaymentEvent(TypedDict):
    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]
```

Implement the validator:

```python
validate(payload: dict[str, object], schema: type) -> list[str]
```

The function should:

- Read the expected field types using `typing.get_type_hints`.
- Use `typing.get_origin` and `typing.get_args` to understand `Literal[...]` and `dict[...]` hints.
- Report a wrong type for plain fields (`str`, `int`).
- Report a value that is not one of the allowed `Literal` options.
- Check both keys and values of `dict[str, str]` fields.
- Report missing **required** fields (the optional `metadata` may be absent).
- Report fields that are not part of the schema.
- Return an empty list when the payload is valid.

## Implementation

### How the type hints are read

| Hint | `get_origin(hint)` | `get_args(hint)` | Check performed |
| --- | --- | --- | --- |
| `str` | `None` | `()` | Exact type check |
| `int` | `None` | `()` | Exact type check (rejects `True`/`False`) |
| `Literal["INR", "USD"]` | `Literal` | `("INR", "USD")` | Value must be one of the options |
| `dict[str, str]` | `dict` | `(str, str)` | Must be a dict; every key and value checked |

`PaymentEvent.__required_keys__` tells the validator which fields are mandatory; fields wrapped in `NotRequired[...]` are left out of it.

### Input

```python
{"event_id": 123, "amount": "500", "currency": "EUR"}
```

### Expected Output

```text
['event_id: expected str, got int', 'amount: expected int, got str', 'currency: expected one of INR, USD, got EUR']
```

## Concepts Practised

- **TypedDict:** Describing the shape of a dictionary with typed keys.
- **NotRequired:** Marking a TypedDict field as optional.
- **Literal Types:** Restricting a field to a fixed set of values.
- **get_type_hints():** Reading annotations of a class at runtime.
- **get_origin() / get_args():** Breaking a generic hint into its outer and inner parts.
- **type() vs isinstance():** Using an exact type check so `bool` is not accepted as `int`.
- **Error Accumulation:** Collecting all errors in a list instead of stopping early.
- **Helper Functions:** Splitting the validation into small, readable functions.

## Running the Program

From the repository root:

```powershell
uv run python features\t01-python-syntax-dynamic-typing-type-hints\t01-p05-webhook-payload-validator-using-type-hints\webhook_validator.py
```

Output:

```text
['event_id: expected str, got int', 'amount: expected int, got str', 'currency: expected one of INR, USD, got EUR']
[]
['event_id: missing required field', 'amount: expected int, got bool', 'currency: missing required field', "metadata['order_id']: expected str, got int", 'refund: unexpected field']
```

## Code Quality Checks

```powershell
uv run ruff check features\t01-python-syntax-dynamic-typing-type-hints\t01-p05-webhook-payload-validator-using-type-hints
uv run mypy features\t01-python-syntax-dynamic-typing-type-hints\t01-p05-webhook-payload-validator-using-type-hints\webhook_validator.py
```

## Industry Relevance

Runtime validation generated from type hints is the core idea behind libraries such as **Pydantic** and **FastAPI**. Keeping the schema in a single typed definition prevents the validator and the data model from drifting apart, which protects payment systems from processing malformed events.
