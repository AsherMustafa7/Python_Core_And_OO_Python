# Problem 7.4 - Parking Lot Management (Intermediate)
#
# What we have to do:
#     A mall parking system issues increasing ticket IDs starting from 1,
#     tracks free slots, and charges Rs. 30 per hour when a car leaves.
#
#     Create class ParkingLot(capacity) with:
#         - park(plate) -> ticket_id  (raises LotFullError when full)
#         - leave(ticket_id, hours) -> fee  (raises InvalidTicketError if unknown)
#         - read-only property available_slots
#
#     Sample Input :
#         lot = ParkingLot(2)
#         lot.park("TN01AB1234")
#         lot.park("TN02CD5678")
#         lot.park("TN03EF9999")
#         lot.leave(1, hours=3)
#         print(lot.available_slots)
#     Sample Output:
#         1
#         2
#         LotFullError: No free slots
#         90
#         1
#
# Hint:
#     - Store active parked cars in a dict: {ticket_id: plate}.
#     - available_slots is simply capacity - len(active_tickets).


class LotFullError(Exception):
    # Raised when a car tries to park in a full lot
    pass


class InvalidTicketError(Exception):
    # Raised when leave() is called with a ticket ID that is not active
    pass


class ParkingLot:
    HOURLY_RATE: int = 30

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._next_ticket_id = 1
        # Maps active ticket_id -> car license plate
        self._parked: dict[int, str] = {}

    @property
    def available_slots(self) -> int:
        # Read-only computed property
        return self._capacity - len(self._parked)

    def park(self, plate: str) -> int:
        if self.available_slots == 0:
            raise LotFullError("No free slots")

        ticket_id = self._next_ticket_id
        self._next_ticket_id += 1
        self._parked[ticket_id] = plate
        return ticket_id

    def leave(self, ticket_id: int, hours: int) -> int:
        if ticket_id not in self._parked:
            raise InvalidTicketError(f"Unknown ticket ID: {ticket_id}")
        if hours < 0:
            raise ValueError("hours cannot be negative")

        # Free the slot and compute the fee
        del self._parked[ticket_id]
        return hours * self.HOURLY_RATE


# Sample run from the problem statement
if __name__ == "__main__":
    lot = ParkingLot(2)
    print(lot.park("TN01AB1234"))
    print(lot.park("TN02CD5678"))

    try:
        lot.park("TN03EF9999")
    except LotFullError as error:
        print(f"LotFullError: {error}")

    print(lot.leave(1, hours=3))
    print(lot.available_slots)
