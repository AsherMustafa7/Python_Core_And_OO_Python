# Problem 9.1 - Flooring Cost Estimator for Mixed Room Shapes (Easy)
#
# What we have to do:
#     An interior-design firm estimates tiling cost for rooms shaped as
#     rectangles, circles, and triangles.
#
#     Create base class Shape with area(), and subclasses Rectangle,
#     Circle, and Triangle. Write estimate_cost(shapes, rate_per_sqm) that
#     works for ANY shape without ever checking its type (polymorphism).
#
#     Sample Input :
#         shapes = [Rectangle(5, 4), Circle(2), Triangle(base=6, height=3)]
#         estimate_cost(shapes, rate_per_sqm=50)
#     Sample Output:
#         areas = [20.0, 12.57, 9.0]
#         total_area = 41.57
#         cost = 2078.32
#
# Hint:
#     - Every subclass overrides area() with its own geometry formula.
#     - estimate_cost() simply calls shape.area() on every item in the list.

import math


class Shape:
    def area(self) -> float:
        raise NotImplementedError("Subclasses must implement area()")


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return float(self.width * self.height)


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius * self.radius


class Triangle(Shape):
    def __init__(self, base: float, height: float) -> None:
        self.base = base
        self.height = height

    def area(self) -> float:
        return 0.5 * self.base * self.height


def estimate_cost(
    shapes: list[Shape], rate_per_sqm: float
) -> tuple[list[float], float, float]:
    # Polymorphism: call shape.area() without checking which subclass it is
    raw_areas: list[float] = []
    rounded_areas: list[float] = []

    for shape in shapes:
        shape_area = shape.area()
        raw_areas.append(shape_area)
        rounded_areas.append(round(shape_area, 2))

    raw_total = sum(raw_areas)
    total_area = round(raw_total, 2)
    cost = round(raw_total * rate_per_sqm, 2)
    return rounded_areas, total_area, cost


# Sample run from the problem statement
if __name__ == "__main__":
    shapes: list[Shape] = [Rectangle(5, 4), Circle(2), Triangle(base=6, height=3)]
    areas, total_area, cost = estimate_cost(shapes, rate_per_sqm=50)
    print(f"areas = {areas}")
    print(f"total_area = {total_area}")
    print(f"cost = {cost}")
