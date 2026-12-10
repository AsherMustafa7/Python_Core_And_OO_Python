# Problem 10.5 - Event-Sourced Account with Typed Events (Hard)
#
# What we have to do:
#     A bank stores every account change as an immutable event so auditors
#     can replay account history at any time.
#
#     - Create frozen, slotted, keyword-only dataclasses Deposited and
#       Withdrawn.
#     - Write to_dict(event) and from_dict(data) using a type registry.
#     - Unknown event types must raise UnknownEventError.
#     - Write replay(events) -> int that derives the final balance.
#
#     Sample Input :
#         events = [Deposited(account_id="A1", amount=500),
#                   Withdrawn(account_id="A1", amount=200)]
#         print(replay(events))
#         print([to_dict(e) for e in events])
#     Sample Output:
#         300
#         [{'type': 'Deposited', 'account_id': 'A1', 'amount': 500},
#          {'type': 'Withdrawn', 'account_id': 'A1', 'amount': 200}]
#
# Hint:
#     - @dataclass(frozen=True, slots=True, kw_only=True) makes events
#       immutable, memory-efficient, and explicit at call sites.
#     - Include "type": type(event).__name__ in to_dict() so from_dict()
#       knows which dataclass to rebuild.

from dataclasses import asdict, dataclass


class UnknownEventError(Exception):
    # Raised when from_dict receives an event type not in the registry
    pass


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    account_id: str
    amount: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    account_id: str
    amount: int


# Union type alias for all supported bank events
BankEvent = Deposited | Withdrawn

# Registry mapping event type name -> dataclass
EVENT_REGISTRY: dict[str, type[Deposited] | type[Withdrawn]] = {
    "Deposited": Deposited,
    "Withdrawn": Withdrawn,
}


def to_dict(event: BankEvent) -> dict[str, object]:
    # Add the event class name first, followed by all event fields
    data: dict[str, object] = {"type": type(event).__name__}
    for key, value in asdict(event).items():
        data[key] = value
    return data


def from_dict(data: dict[str, object]) -> BankEvent:
    event_type = data.get("type")
    if not isinstance(event_type, str) or event_type not in EVENT_REGISTRY:
        raise UnknownEventError(f"Unknown event type: {event_type!r}")

    account_id = str(data["account_id"])
    raw_amount = data["amount"]
    if not isinstance(raw_amount, int) or isinstance(raw_amount, bool):
        raise TypeError("amount must be an int")

    event_cls = EVENT_REGISTRY[event_type]
    return event_cls(account_id=account_id, amount=raw_amount)


def replay(events: list[BankEvent]) -> int:
    # Rebuild the account balance by replaying every event in order
    balance = 0
    for event in events:
        if isinstance(event, Deposited):
            balance += event.amount
        elif isinstance(event, Withdrawn):
            balance -= event.amount
    return balance


# Sample run from the problem statement
if __name__ == "__main__":
    events: list[BankEvent] = [
        Deposited(account_id="A1", amount=500),
        Withdrawn(account_id="A1", amount=200),
    ]
    print(replay(events))
    serialized: list[dict[str, object]] = []
    for event in events:
        serialized.append(to_dict(event))
    print(serialized)
