# Problem 11.4 - Bulk Customer Import with ExceptionGroup (Hard)
#
# What we have to do:
#     A CRM imports thousands of customer records. Instead of failing on
#     the very first bad record, validate EVERY record, collect all errors,
#     raise ONE ExceptionGroup at the end, and handle them by type using
#     Python 3.11+'s "except*" syntax.
#
#     Sample Input :
#         records = [{"id": 1, "age": 30}, {"id": 2, "age": -5},
#                    {"id": 3}, {"id": 4, "age": "x"}]
#         import_customers(records)
#     Sample Output:
#         imported ids: [1]
#         ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
#         KeyError group: ['id 3: missing age']
#
# Hint:
#     - Collect ValueError and KeyError instances in an errors list.
#     - Raise ExceptionGroup("import errors", errors) if any errors exist.
#     - Use "except* ValueError as eg:" and "except* KeyError as eg:" to
#       handle each error type in its own group.


def validate_records(
    records: list[dict[str, object]],
) -> tuple[list[object], list[Exception]]:
    imported: list[object] = []
    errors: list[Exception] = []

    for record in records:
        rec_id = record.get("id")
        if "age" not in record:
            errors.append(KeyError(f"id {rec_id}: missing age"))
            continue

        age = record["age"]
        if not isinstance(age, int) or isinstance(age, bool):
            errors.append(ValueError(f"id {rec_id}: age must be int"))
            continue

        if age < 0:
            errors.append(ValueError(f"id {rec_id}: age must be >= 0"))
            continue

        imported.append(rec_id)

    return imported, errors


def import_customers(records: list[dict[str, object]]) -> None:
    imported, errors = validate_records(records)
    print(f"imported ids: {imported}")

    if len(errors) == 0:
        return

    try:
        raise ExceptionGroup("customer import failed", errors)
    except* ValueError as val_group:
        messages = [str(err) for err in val_group.exceptions]
        print(f"ValueError group: {messages}")
    except* KeyError as key_group:
        # Use err.args[0] so KeyError does not add extra quotes around the text
        messages = [str(err.args[0]) for err in key_group.exceptions]
        print(f"KeyError group: {messages}")


# Sample run from the problem statement
if __name__ == "__main__":
    records: list[dict[str, object]] = [
        {"id": 1, "age": 30},
        {"id": 2, "age": -5},
        {"id": 3},
        {"id": 4, "age": "x"},
    ]
    import_customers(records)
