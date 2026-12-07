# Patient BMI Screening

## Problem Overview

A clinic check-in app calculates a patient's Body Mass Index (BMI) from their weight and height, then tags the patient with a category for the doctor.

The objective is to write a function that validates its inputs, computes BMI, and returns **two values** cleanly as a tuple.

## Requirements

Implement the following function:

```python
bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]
```

### BMI Categories

| BMI Range | Category |
| --- | --- |
| Below 18.5 | `Underweight` |
| 18.5 to < 25 | `Normal` |
| 25 to < 30 | `Overweight` |
| 30 and above | `Obese` |

The function should:

- Reject zero or negative `weight_kg` or `height_m` with `ValueError`.
- Round BMI to 2 decimal places.
- Return `(bmi, category)`.

## Implementation

### Input

```python
bmi_and_category(70, 1.75)
bmi_and_category(95, 1.70)
```

### Expected Output

```text
(22.86, 'Normal')
(32.87, 'Obese')
```

## Concepts Practised

- **Multiple Return Values:** Returning a `(float, str)` tuple from a function.
- **Boundary Validation:** Checking for invalid inputs before running calculations.
- **if / elif / else Chains:** Mapping numeric ranges to clear labels.

## Running the Program

From the repository root:

```powershell
uv run python features\t04-functions\t04-p02-patient-bmi-screening\bmi_screening.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t04-functions\t04-p02-patient-bmi-screening
uv run mypy features\t04-functions\t04-p02-patient-bmi-screening\bmi_screening.py
```

## Industry Relevance

Healthcare, finance and form-processing systems validate inputs at the function boundary so bad data (like a height of `0`) never causes crashes like `ZeroDivisionError` deeper in the application.
