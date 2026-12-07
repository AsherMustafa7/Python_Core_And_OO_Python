# Problem 4.3 - Multi-Channel Alert Dispatcher (Intermediate)
#
# What we have to do:
#     An operations team sends the same alert to many on-call engineers
#     through different channels (SMS, email, Slack), sometimes with extra
#     details like region or ticket ID.
#
#     Write notify(channel, message, *recipients, priority='normal', **metadata):
#         - return a list with one dispatch dictionary per recipient
#         - each record has: channel, to, msg, priority, plus all metadata
#         - metadata must be copied into every single record
#
#     Sample Input : notify("sms", "Server down", "ops1", "ops2",
#                           priority="high", region="south")
#     Sample Output:
#         [{'channel': 'sms', 'to': 'ops1', 'msg': 'Server down',
#           'priority': 'high', 'region': 'south'},
#          {'channel': 'sms', 'to': 'ops2', 'msg': 'Server down',
#           'priority': 'high', 'region': 'south'}]
#
# Hint:
#     - *recipients collects any number of positional recipient names into
#       a tuple.
#     - priority='normal' comes after *recipients, so it is keyword-only.
#     - **metadata collects any extra keyword arguments into a dict.
#     - Create a fresh dictionary for every recipient and copy each key
#       from metadata into it.


def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: object,
) -> list[dict[str, object]]:
    # List that will hold one alert dictionary per recipient
    records: list[dict[str, object]] = []

    for recipient in recipients:
        # Build the base alert record for this recipient
        record: dict[str, object] = {
            "channel": channel,
            "to": recipient,
            "msg": message,
            "priority": priority,
        }

        # Copy all extra metadata fields into this record
        for key, value in metadata.items():
            record[key] = value

        records.append(record)

    return records


# Sample run from the problem statement
dispatches = notify(
    "sms",
    "Server down",
    "ops1",
    "ops2",
    priority="high",
    region="south",
)
print(dispatches)
