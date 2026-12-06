# Delivery Route Waypoints with Tuples

## Problem Overview

A food delivery app stores each stop on a route as a `(latitude, longitude)` pair. These coordinates must never be changed by accident by other parts of the code.

The objective is to store the stops as **tuples** (which are immutable), unpack the start and end points, compute the bounding box of the route, and show that modifying a tuple raises a `TypeError`.

## Requirements

Implement the following function:

```python
get_bounding_box(points: list[tuple[float, float]]) -> tuple[float, float, float, float]
```

The program should:

- Take the first stop as the start and the last stop as the end.
- Unpack a point into separate `latitude` and `longitude` variables.
- Return the bounding box as `(min_lat, max_lat, min_lon, max_lon)`.
- Raise a `ValueError` if the list of points is empty.
- Show that `start[0] = 14.00` raises a `TypeError`.

## Implementation

### Input

```python
[(13.08, 80.27), (13.00, 80.20), (12.97, 80.22)]
```

### Expected Output

```text
start = (13.08, 80.27)
end = (12.97, 80.22)
bounding_box = (12.97, 13.08, 80.2, 80.27)
```

### Full Program Output

```text
start = (13.08, 80.27)
end = (12.97, 80.22)
bounding_box = (12.97, 13.08, 80.2, 80.27)
start latitude = 13.08, start longitude = 80.27
Cannot modify a tuple: 'tuple' object does not support item assignment
```

## Concepts Practised

- **Tuples:** Fixed, immutable groups of values.
- **Tuple Unpacking:** `latitude, longitude = point` and `for latitude, longitude in points`.
- **Negative Indexing:** `waypoints[-1]` gives the last stop.
- **min() and max():** Finding the edges of the bounding box.
- **Type Aliases:** `Point = tuple[float, float]` makes the hints easier to read.
- **try / except:** Catching the `TypeError` raised when changing a tuple.

## Why `# type: ignore[index]`?

mypy already knows tuples cannot be changed, so it reports an error on `start[0] = 14.00` **before** the program runs. Since this line is a deliberate mistake used for demonstration, the `# type: ignore[index]` comment tells mypy to skip that one line.

## Running the Program

From the repository root:

```powershell
uv run python features\t02-list-tuple-dict-and-set\t02-p02-delivery-route-waypoints-with-tuples\route_waypoints.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t02-list-tuple-dict-and-set\t02-p02-delivery-route-waypoints-with-tuples
uv run mypy features\t02-list-tuple-dict-and-set\t02-p02-delivery-route-waypoints-with-tuples\route_waypoints.py
```

## Industry Relevance

Mapping, logistics and ride-hailing apps rely on coordinates that must stay correct. Storing them in immutable tuples prevents accidental changes, and bounding boxes are used to zoom maps and filter nearby locations.
