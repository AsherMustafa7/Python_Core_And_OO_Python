# Logistics Unit Conversion Module

## Problem Overview

A shipping company converts distances and weights across many services. The conversion module must work both as an importable library (printing nothing on import) and as a quick command-line tool.

The objective is to create `logistics/units.py` with module-level constants, `km_to_miles`, `kg_to_lb`, and a `main()` function guarded by `if __name__ == "__main__":`.

## Requirements

- Constants: `KM_TO_MILES = 0.621371`, `KG_TO_LB = 2.20462`.
- Functions: `km_to_miles(km: float) -> float` and `kg_to_lb(kg: float) -> float`.
- `main()` guarded by `if __name__ == "__main__":` so `python -m logistics.units 5 km` prints `3.11 miles`, while `import logistics.units` prints nothing.

## Implementation

### Input

```powershell
uv run python -m logistics.units 5 km
```

### Expected Output

```text
3.11 miles
```

## Concepts Practised

- **`if __name__ == "__main__":` Guard:** Separating CLI execution from library imports.
- **Running Modules with `-m`:** Executing a module inside a package via `python -m logistics.units`.
- **Module-Level Constants:** Defining conversion factors once in `UPPER_SNAKE_CASE`.
- **`sys.argv`:** Reading command-line arguments.

## Running the Program

From the problem folder:

```powershell
cd features\t05-modules\t05-p02-logistics-unit-conversion-module
uv run python -m logistics.units 5 km
```

## Code Quality Checks

```powershell
uv run ruff check features\t05-modules\t05-p02-logistics-unit-conversion-module
uv run mypy features\t05-modules\t05-p02-logistics-unit-conversion-module\logistics
```

## Industry Relevance

Shipping, scientific and finance utilities are routinely written so other services can import their functions directly while engineers can also run them from the terminal for quick checks.
