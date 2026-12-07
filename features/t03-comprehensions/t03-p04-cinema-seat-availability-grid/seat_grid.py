# Problem 3.4 - Cinema Seat Availability Grid (Intermediate)
#
# What we have to do:
#     A ticketing platform stores a cinema seat map as a 2D list (a list of
#     rows), where 1 means the seat is booked and 0 means the seat is free.
#
#     - Use a nested comprehension to list all free seats as labels made of
#       the row letter and seat number, like "A2" or "B1".
#     - Work out how full each row is, as a percentage.
#     - Use zip(*grid) to work out how full each column is.
#
#     Sample Input : grid = [[1, 0, 1],
#                            [0, 0, 1],
#                            [1, 1, 0]]
#     Sample Output: free = ['A2', 'B1', 'B2', 'C3']
#                    row_occupancy = [66.7, 33.3, 66.7]
#
# Hint:
#     - enumerate(grid) gives (row_index, row) pairs, starting from 0.
#     - Row index 0 is "A", 1 is "B", 2 is "C" ... and seat numbers start at 1.
#     - A nested comprehension has two "for" parts, read left to right just
#       like two nested loops.
#     - Occupancy % = booked seats / total seats x 100. sum(row) counts the 1s.
#     - zip(*grid) turns rows into columns:
#           [[1, 0, 1], [0, 0, 1], [1, 1, 0]] -> (1, 0, 1), (0, 0, 1), (1, 1, 0)
#                                                column 1, column 2, column 3

ROW_LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def seat_label(row_index: int, seat_index: int) -> str:
    # Row 0, seat 1 (index 1) -> "A2"
    return f"{ROW_LETTERS[row_index]}{seat_index + 1}"


def occupancy_percent(seats: list[int] | tuple[int, ...]) -> float:
    # Booked seats are 1, so sum() gives the number of booked seats
    booked = sum(seats)
    return round(booked / len(seats) * 100, 1)


def free_seats(grid: list[list[int]]) -> list[str]:
    # The same logic written as normal nested loops would be:
    #     free = []
    #     for row_index, row in enumerate(grid):
    #         for seat_index, seat in enumerate(row):
    #             if seat == 0:
    #                 free.append(seat_label(row_index, seat_index))
    #
    # The nested list comprehension below does exactly that
    free = [
        seat_label(row_index, seat_index)
        for row_index, row in enumerate(grid)
        for seat_index, seat in enumerate(row)
        if seat == 0
    ]
    return free


def row_occupancy(grid: list[list[int]]) -> list[float]:
    # One percentage for every row
    return [occupancy_percent(row) for row in grid]


def column_occupancy(grid: list[list[int]]) -> list[float]:
    # zip(*grid) gives us the columns, then one percentage for every column
    return [occupancy_percent(column) for column in zip(*grid)]


# Sample run from the problem statement
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0],
]

print(f"free = {free_seats(grid)}")
print(f"row_occupancy = {row_occupancy(grid)}")
print(f"column_occupancy = {column_occupancy(grid)}")
