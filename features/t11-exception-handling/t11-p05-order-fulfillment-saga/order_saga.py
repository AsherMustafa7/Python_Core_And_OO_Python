# Problem 11.5 - Order Fulfillment with Rollback of Completed Steps (Hard)
#
# What we have to do:
#     Fulfilling an order runs three steps:
#         1. reserve_stock    (compensate: release_stock)
#         2. charge_card      (compensate: refund)
#         3. create_shipment  (compensate: cancel_shipment)
#
#     Implement a Saga runner:
#         - Run each step's action in order and log "<step>:ok".
#         - If any step fails, log "<step>:FAILED" and run the compensation
#           of every ALREADY-COMPLETED step in REVERSE order.
#         - If a compensation itself fails, log it and still run the rest.
#
#     Sample Output:
#         ['reserve_stock:ok', 'charge_card:ok', 'create_shipment:FAILED',
#          'refund:ok', 'release_stock:ok']
#
# Hint:
#     - Keep a list of completed steps. On failure, loop through
#       reversed(completed) so rollback happens in exact reverse order.

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class SagaStep:
    name: str
    action: Callable[[], None]
    compensate_name: str
    compensate: Callable[[], None]


def run_saga(steps: list[SagaStep]) -> list[str]:
    log: list[str] = []
    completed: list[SagaStep] = []

    for step in steps:
        try:
            step.action()
        except RuntimeError:
            log.append(f"{step.name}:FAILED")
            # Roll back completed steps in reverse order
            for done_step in reversed(completed):
                try:
                    done_step.compensate()
                except RuntimeError:
                    log.append(f"{done_step.compensate_name}:FAILED")
                else:
                    log.append(f"{done_step.compensate_name}:ok")
            break
        else:
            log.append(f"{step.name}:ok")
            completed.append(step)

    return log


def ok() -> None:
    # Simulates a step or compensation that succeeds
    pass


def fail() -> None:
    # Simulates a step that fails at runtime
    raise RuntimeError("step failed")


# Sample run from the problem statement
if __name__ == "__main__":
    steps = [
        SagaStep("reserve_stock", ok, "release_stock", ok),
        SagaStep("charge_card", ok, "refund", ok),
        SagaStep("create_shipment", fail, "cancel_shipment", ok),
    ]
    print(run_saga(steps))
