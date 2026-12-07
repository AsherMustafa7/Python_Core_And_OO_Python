# Problem 2.1 - Hospital OPD Queue Manager (Easy)
#
# What we have to do:
#     A hospital outpatient desk (OPD) registers patients in the order they
#     arrive. Emergency cases jump to the front of the queue, and some
#     patients cancel their visit.
#
#     Process a list of operations on a Python list:
#         ("register", name)  -> add the patient at the end of the queue
#         ("emergency", name) -> add the patient at the front of the queue
#         ("cancel", name)    -> remove the patient from the queue
#         ("next",)           -> serve the first patient in the queue
#
#     Return who was served and who is still waiting.
#
#     Sample Input : [("register", "Ravi"), ("register", "Meena"),
#                     ("emergency", "Kiran"), ("next",),
#                     ("cancel", "Meena"), ("next",)]
#     Sample Output: served = ['Kiran', 'Ravi']
#                    waiting = []
#
# Hint:
#     - Keep two lists: one for patients waiting, one for patients served.
#     - append() adds at the end, insert(0, name) adds at the front.
#     - remove(name) deletes a patient, pop(0) takes out the first patient.
#     - The first item of each tuple tells you which operation to do.


def process_opd(operations: list[tuple[str, ...]]) -> tuple[list[str], list[str]]:
    # Patients standing in the queue, in order
    waiting: list[str] = []
    # Patients who have already seen the doctor
    served: list[str] = []

    for operation in operations:
        # The first item is the name of the operation
        action = operation[0]

        if action == "register":
            # Normal patient goes to the back of the queue
            waiting.append(operation[1])

        elif action == "emergency":
            # Emergency patient goes to the front of the queue
            waiting.insert(0, operation[1])

        elif action == "cancel":
            # Remove the patient only if they are actually waiting
            name = operation[1]
            if name in waiting:
                waiting.remove(name)

        elif action == "next":
            # Serve the first patient, but only if someone is waiting
            if len(waiting) > 0:
                patient = waiting.pop(0)
                served.append(patient)

        else:
            # Any other operation name is a mistake
            raise ValueError(f"Unknown operation: {action}")

    return served, waiting


# Sample run from the problem statement
operations: list[tuple[str, ...]] = [
    ("register", "Ravi"),
    ("register", "Meena"),
    ("emergency", "Kiran"),
    ("next",),
    ("cancel", "Meena"),
    ("next",),
]

served, waiting = process_opd(operations)
print(f"served = {served}")
print(f"waiting = {waiting}")
