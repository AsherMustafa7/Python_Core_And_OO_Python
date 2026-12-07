# Problem 2.5 - Card Fraud Velocity Detector (Hard)
#
# What we have to do:
#     A payments company flags a card when:
#         Rule 1 (VELOCITY)       : more than 3 transactions within 60 seconds
#         Rule 2 (DEVICE_HOPPING) : 3 or more different devices within
#                                   10 minutes (600 seconds)
#
#     Process the transactions in time order. For every card keep a
#     "sliding window" of its recent transactions using a deque, and use a
#     set to count the different devices. Report only the FIRST transaction
#     that breaks each rule for a card.
#
#     Each transaction is (txn_id, card, device, timestamp_seconds).
#
#     Sample Input : [("T1", "C1", "D1", 0), ("T2", "C1", "D1", 10),
#                     ("T3", "C1", "D1", 20), ("T4", "C1", "D1", 30),
#                     ("T5", "C2", "D1", 35), ("T6", "C2", "D2", 100),
#                     ("T7", "C2", "D3", 200)]
#     Sample Output: [('T4', 'VELOCITY'), ('T7', 'DEVICE_HOPPING')]
#
# Hint:
#     - A deque is like a list, but removing from the front with popleft()
#       is fast. That is perfect for a sliding window.
#     - For each new transaction: add it to the right of the window, then
#       remove old entries from the left that are outside the time window.
#     - After cleaning, len(window) tells how many recent transactions exist.
#     - Put the devices of the window into a set; len(set) gives the number
#       of DIFFERENT devices.
#     - Remember (card, rule) pairs that were already flagged in a set, so
#       each rule is reported only once per card.

from collections import deque

# Rule 1 settings
VELOCITY_MAX_TXNS = 3
VELOCITY_WINDOW_SECONDS = 60

# Rule 2 settings
DEVICE_MIN_COUNT = 3
DEVICE_WINDOW_SECONDS = 600

# A type alias: (txn_id, card, device, timestamp_seconds)
Transaction = tuple[str, str, str, int]


def get_timestamp(transaction: Transaction) -> int:
    # The timestamp is the 4th item of the transaction tuple
    return transaction[3]


def detect_fraud(transactions: list[Transaction]) -> list[tuple[str, str]]:
    # For each card: deque of recent timestamps (for Rule 1)
    recent_times: dict[str, deque[int]] = {}
    # For each card: deque of recent (timestamp, device) pairs (for Rule 2)
    recent_devices: dict[str, deque[tuple[int, str]]] = {}
    # (card, rule) pairs that were already reported
    already_flagged: set[tuple[str, str]] = set()
    # Final list of (txn_id, rule) alerts
    alerts: list[tuple[str, str]] = []

    # Make sure transactions are processed in time order
    ordered = sorted(transactions, key=get_timestamp)

    for txn_id, card, device, timestamp in ordered:
        # First time we see this card: create empty windows for it
        if card not in recent_times:
            recent_times[card] = deque()
            recent_devices[card] = deque()

        # ----- Rule 1: VELOCITY -----
        times = recent_times[card]
        times.append(timestamp)

        # Remove timestamps that are older than 60 seconds
        while timestamp - times[0] > VELOCITY_WINDOW_SECONDS:
            times.popleft()

        # More than 3 transactions left in the window means fraud
        too_many_txns = len(times) > VELOCITY_MAX_TXNS
        not_reported_yet = (card, "VELOCITY") not in already_flagged
        if too_many_txns and not_reported_yet:
            alerts.append((txn_id, "VELOCITY"))
            already_flagged.add((card, "VELOCITY"))

        # ----- Rule 2: DEVICE_HOPPING -----
        devices = recent_devices[card]
        devices.append((timestamp, device))

        # Remove entries that are older than 10 minutes
        while timestamp - devices[0][0] > DEVICE_WINDOW_SECONDS:
            devices.popleft()

        # Put the devices in a set to keep only the different ones
        distinct_devices: set[str] = set()
        for entry in devices:
            distinct_devices.add(entry[1])

        # 3 or more different devices in the window means fraud
        too_many_devices = len(distinct_devices) >= DEVICE_MIN_COUNT
        not_reported_yet = (card, "DEVICE_HOPPING") not in already_flagged
        if too_many_devices and not_reported_yet:
            alerts.append((txn_id, "DEVICE_HOPPING"))
            already_flagged.add((card, "DEVICE_HOPPING"))

    return alerts


# Sample run from the problem statement
transactions: list[Transaction] = [
    ("T1", "C1", "D1", 0),
    ("T2", "C1", "D1", 10),
    ("T3", "C1", "D1", 20),
    ("T4", "C1", "D1", 30),
    ("T5", "C2", "D1", 35),
    ("T6", "C2", "D2", 100),
    ("T7", "C2", "D3", 200),
]

print(detect_fraud(transactions))
