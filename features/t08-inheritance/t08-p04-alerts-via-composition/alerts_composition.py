# Problem 8.4 - Escaping Class Explosion: Alerts via Composition (Hard)
#
# What we have to do:
#     An alerting system suffered "class explosion" with EmailAlert,
#     SmsAlert, UrgentEmailAlert, UrgentSmsAlert, UrgentSlackAlert, etc.
#     Every new channel or priority doubles the number of classes!
#
#     1. Show the inheritance version (at least 6 classes).
#     2. Refactor to composition: Alert(channel, priority) where channel and
#        priority are separate, pluggable objects.
#
#     Sample Input :
#         Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full")
#         Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report")
#     Sample Output:
#         SMS[URGENT]: Disk full
#         EMAIL[NORMAL]: Weekly report
#
# Hint:
#     - With M channels and N priorities:
#           Inheritance needs M x N subclasses.
#           Composition needs only M + N small classes plus 1 Alert class!


# ----- Part 1: Inheritance version (class explosion: 6+ classes) -----


class LegacyAlert:
    channel_name: str = "GENERIC"
    priority_label: str = "NORMAL"

    def send(self, message: str) -> str:
        return f"{self.channel_name}[{self.priority_label}]: {message}"


class EmailAlert(LegacyAlert):
    channel_name = "EMAIL"


class SmsAlert(LegacyAlert):
    channel_name = "SMS"


class SlackAlert(LegacyAlert):
    channel_name = "SLACK"


class UrgentEmailAlert(EmailAlert):
    priority_label = "URGENT"


class UrgentSmsAlert(SmsAlert):
    priority_label = "URGENT"


class UrgentSlackAlert(SlackAlert):
    priority_label = "URGENT"


# ----- Part 2: Refactored Composition version (clean & extensible) -----


class Channel:
    name: str = "GENERIC"


class SmsChannel(Channel):
    name = "SMS"


class EmailChannel(Channel):
    name = "EMAIL"


class SlackChannel(Channel):
    name = "SLACK"


class Priority:
    label: str = "NORMAL"


class Normal(Priority):
    label = "NORMAL"


class Urgent(Priority):
    label = "URGENT"


class Alert:
    # Alert HAS-A channel and HAS-A priority (composition)
    def __init__(self, channel: Channel, priority: Priority) -> None:
        self.channel = channel
        self.priority = priority

    def send(self, message: str) -> str:
        return f"{self.channel.name}[{self.priority.label}]: {message}"


# Sample runs from the problem statement
if __name__ == "__main__":
    print(Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full"))
    print(Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report"))
