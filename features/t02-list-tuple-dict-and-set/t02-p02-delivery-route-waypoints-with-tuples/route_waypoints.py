# Problem 2.2 - Delivery Route Waypoints with Tuples (Easy)
#
# What we have to do:
#     A food delivery app stores each stop as a (latitude, longitude) pair.
#     These pairs must not be changed by mistake by other parts of the code,
#     so we store them as tuples, which cannot be modified.
#
#     Given a list of coordinate tuples:
#         - unpack the start point and the end point
#         - compute the bounding box (min_lat, max_lat, min_lon, max_lon)
#         - show that trying to change a tuple raises TypeError
#
#     Sample Input : [(13.08, 80.27), (13.00, 80.20), (12.97, 80.22)]
#     Sample Output: start = (13.08, 80.27)
#                    end = (12.97, 80.22)
#                    bounding_box = (12.97, 13.08, 80.2, 80.27)
#
# Hint:
#     - The first stop is waypoints[0] and the last stop is waypoints[-1].
#     - A tuple can be unpacked into separate variables:
#           latitude, longitude = (13.08, 80.27)
#     - Collect all latitudes in one list and all longitudes in another,
#       then use min() and max() on them.
#     - Put the code that changes a tuple inside try / except TypeError.

# A type alias: one point is a tuple of (latitude, longitude)
Point = tuple[float, float]


def get_bounding_box(points: list[Point]) -> tuple[float, float, float, float]:
    # We need at least one point to build a box
    if len(points) == 0:
        raise ValueError("points list cannot be empty")

    latitudes: list[float] = []
    longitudes: list[float] = []

    # Tuple unpacking: each point is split into latitude and longitude
    for latitude, longitude in points:
        latitudes.append(latitude)
        longitudes.append(longitude)

    # The box is made from the smallest and largest values
    min_lat = min(latitudes)
    max_lat = max(latitudes)
    min_lon = min(longitudes)
    max_lon = max(longitudes)

    return (min_lat, max_lat, min_lon, max_lon)


# Sample run from the problem statement
waypoints: list[Point] = [(13.08, 80.27), (13.00, 80.20), (12.97, 80.22)]

# First and last stop of the route
start = waypoints[0]
end = waypoints[-1]

# Unpack the start point into two separate variables
start_lat, start_lon = start

bounding_box = get_bounding_box(waypoints)

print(f"start = {start}")
print(f"end = {end}")
print(f"bounding_box = {bounding_box}")
print(f"start latitude = {start_lat}, start longitude = {start_lon}")

# Tuples are immutable, so changing one value raises TypeError.
# The "type: ignore" tells mypy we are making this mistake on purpose.
try:
    start[0] = 14.00  # type: ignore[index]
except TypeError as error:
    print(f"Cannot modify a tuple: {error}")
