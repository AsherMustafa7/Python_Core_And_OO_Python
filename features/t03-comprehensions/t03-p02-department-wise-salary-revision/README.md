# Department-wise Salary Revision

## Problem Overview

HR has approved a 10 percent salary raise, but only for employees in the Engineering (`"Eng"`) department.

The objective is to use a **dict comprehension** to produce a new mapping of employee names to their revised salaries (rounded to whole rupees) for Engineering employees only.

## Requirements

Implement the following function:

```python
revise_salaries(employees: dict[str, Employee], dept: str) -> dict[str, int]
```

The function should:

- Filter employees by the given department (`"Eng"`).
- Increase each matching employee's salary by 10 percent (`* 1.10`).
- Round the revised salary to a whole integer using `round()`.
- Return a dictionary of `{name: revised_salary}` using a dict comprehension.

## Implementation

### Input

```python
employees = {
    "Asha": {"dept": "Eng", "salary": 80000},
    "Ravi": {"dept": "HR", "salary": 50000},
    "Meena": {"dept": "Eng", "salary": 90000},
}
```

### Expected Output

```text
{'Asha': 88000, 'Meena': 99000}
```

### Step-by-Step Breakdown

| Employee | Dept | Original Salary | Included? | Revised Salary |
| --- | --- | --- | --- | --- |
| Asha | Eng | 80000 | Yes | 88000 |
| Ravi | HR | 50000 | No | – |
| Meena | Eng | 90000 | Yes | 99000 |

## Concepts Practised

- **Dict Comprehension:** Building a filtered and transformed dictionary cleanly.
- **dict.items():** Iterating over keys and values together.
- **TypedDict:** Typing structured dictionary values for strict `mypy`.
- **Constants:** Keeping `RAISE_MULTIPLIER = 1.10` in one place.

## Running the Program

From the repository root:

```powershell
uv run python features\t03-comprehensions\t03-p02-department-wise-salary-revision\salary_revision.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t03-comprehensions\t03-p02-department-wise-salary-revision
uv run mypy features\t03-comprehensions\t03-p02-department-wise-salary-revision\salary_revision.py
```

## Industry Relevance

Payroll, pricing and configuration systems frequently apply bulk updates to subsets of records. Dict comprehensions make these transformations concise and easy to audit.
