# Problem 11.2 - Safe CSV Upload Processing with Clean-up (Intermediate)
#
# What we have to do:
#     Finance uploads CSV payment files (columns: id,amount). One bad row
#     must NOT stop the rest of the file from processing, and the file
#     must ALWAYS be closed and the temporary lock file removed even if an
#     error happens.
#
#     - Define custom exception InvalidAmountError.
#     - Collect row-level failures as (line_number, message).
#     - Use "with" for file handling and "try / finally" to guarantee
#       removing the temporary lock file.
#
#     Sample Input (sample_payments.csv):
#         id,amount
#         1,100
#         2,abc
#         3,300
#     Sample Output:
#         {'processed': 2, 'failed': [(3, 'invalid amount: abc')], 'total': 400}
#
# Hint:
#     - enumerate(reader, start=2) gives the exact 1-based CSV line number
#       after skipping the header row on line 1.
#     - Wrap the processing in try / finally so lock_path.unlink(missing_ok=True)
#       always runs.

import csv
from pathlib import Path


class InvalidAmountError(Exception):
    # Raised when a CSV row has a non-numeric or negative amount
    pass


def parse_amount(raw_amount: str) -> int:
    try:
        amount = int(raw_amount)
    except ValueError as error:
        raise InvalidAmountError(f"invalid amount: {raw_amount}") from error
    if amount < 0:
        raise InvalidAmountError(f"invalid amount: {raw_amount}")
    return amount


def process_csv(csv_path: Path) -> dict[str, object]:
    lock_path = csv_path.with_suffix(".lock")
    # Create a temporary lock file while processing
    lock_path.write_text("locked", encoding="utf-8")

    processed = 0
    total = 0
    failed: list[tuple[int, str]] = []

    try:
        with csv_path.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            # Header is line 1, so data rows start at line 2
            for line_number, row in enumerate(reader, start=2):
                raw_amount = row.get("amount", "")
                try:
                    amount = parse_amount(raw_amount)
                except InvalidAmountError as error:
                    failed.append((line_number, str(error)))
                else:
                    processed += 1
                    total += amount
    finally:
        # Always remove the temporary lock file, even if something crashes
        lock_path.unlink(missing_ok=True)

    return {"processed": processed, "failed": failed, "total": total}


# Sample run from the problem statement
if __name__ == "__main__":
    sample_file = Path(__file__).parent / "sample_payments.csv"
    print(process_csv(sample_file))
