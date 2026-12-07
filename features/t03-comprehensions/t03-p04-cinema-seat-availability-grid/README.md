# Cinema Seat Availability Grid

## Problem Overview

A ticketing platform represents a cinema hall as a 2D list (a list of rows), where `1` means a seat is booked and `0` means a seat is free.

The objective is to use **nested comprehensions** to flatten the grid into free seat labels (row letter + seat number, like `"A2"`), calculate row occupancy percentages, and use `zip(*grid)` to calculate column occupancy percentages.

## Requirements

Implement the following functions:

```python
free_seats(grid: list[list[int]]) -> list[str]
row_occupancy(grid: list[list[int]]) -> list[float]
column_occupancy(grid: list[list[int]]) -> list[float]
```

The program should:

- Label rows starting from `"A"` and seat numbers starting from `1`.
- Return all seats with value `0` as a flat list of labels.
- Compute each row's occupancy percentage rounded to 1 decimal place.
- Use `zip(*grid)` to transpose the grid and compute each column's occupancy percentage.

## Implementation

### Input

```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0],
]
```

### Expected Output

```text
free = ['A2', 'B1', 'B2', 'C3']
row_occupancy = [66.7, 33.3, 66.7]
column_occupancy = [66.7, 33.3, 66.7]
```

### Grid Visualization

| Row | Seat 1 | Seat 2 | Seat 3 | Occupancy |
| --- | --- | --- | --- | --- |
| A | 1 (booked) | **0 (A2)** | 1 (booked) | 66.7% |
| B | **0 (B1)** | **0 (B2)** | 1 (booked) | 33.3% |
| C | 1 (booked) | 1 (booked) | **0 (C3)** | 66.7% |

## Concepts Practised

- **Nested List Comprehensions:** Flattening a 2D list while filtering.
- **enumerate():** Getting both the index and the value in a loop.
- **zip(*grid):** Unpacking rows to iterate over columns (matrix transpose).
- **Helper Functions:** Keeping `seat_label()` and `occupancy_percent()` small and readable.

## Running the Program

From the repository root:

```powershell
uv run python features\t03-comprehensions\t03-p04-cinema-seat-availability-grid\seat_grid.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t03-comprehensions\t03-p04-cinema-seat-availability-grid
uv run mypy features\t03-comprehensions\t03-p04-cinema-seat-availability-grid\seat_grid.py
```

## Industry Relevance

Seat maps (cinemas, flights, stadiums), spreadsheets and game boards all use 2D grids. Nested comprehensions and `zip(*grid)` are clean, standard idioms for working with rows and columns in Python.
