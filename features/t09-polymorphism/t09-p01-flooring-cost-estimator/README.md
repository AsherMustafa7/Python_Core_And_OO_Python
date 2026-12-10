# Flooring Cost Estimator for Mixed Room Shapes

## Problem Overview

An interior-design firm estimates tiling cost for rooms shaped as rectangles, circles and triangles using a single polymorphic `Shape.area()` interface — without checking types.

## Sample Run

```powershell
uv run python features\t09-polymorphism\t09-p01-flooring-cost-estimator\flooring_estimator.py
```

```text
areas = [20.0, 12.57, 9.0]
total_area = 41.57
cost = 2078.32
```

## Code Quality Checks

```powershell
uv run ruff check features\t09-polymorphism\t09-p01-flooring-cost-estimator
uv run mypy features\t09-polymorphism\t09-p01-flooring-cost-estimator\flooring_estimator.py
```

## Industry Relevance

Coding against a common interface (`shape.area()`) lets you add new shapes later without modifying the cost estimator.
