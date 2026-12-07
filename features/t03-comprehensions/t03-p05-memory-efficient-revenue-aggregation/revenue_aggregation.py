# Problem 3.5 - Memory-Efficient Revenue Aggregation (Hard)
#
# What we have to do:
#     A finance job crashed with an "out of memory" error while adding up a
#     file of one million orders using a list comprehension. The fix was to
#     use a generator expression instead.
#
#     - Generate 1,000,000 orders where amount = i % 2000.
#     - Compute the total of all amounts above 1000 in two ways:
#           (a) using a list comprehension
#           (b) using a generator expression
#     - Measure the peak memory of both with tracemalloc and report the
#       difference.
#
#     Sample Input : n = 1_000_000
#     Sample Output: Total revenue (amount > 1000): 749250000
#                    List comprehension peak memory : ~ 8 MB or more
#                    Generator expression peak memory: < 0.1 MB
#     (The total is exact. Memory numbers depend on your machine.)
#
# Hint:
#     - A list comprehension [ ... ] builds the WHOLE list in memory first.
#     - A generator expression ( ... ) looks the same but uses round
#       brackets. It produces one value at a time, only when asked, so it
#       never stores the whole list.
#     - tracemalloc.start() begins tracking memory,
#       tracemalloc.get_traced_memory() returns (current, peak) in bytes,
#       tracemalloc.stop() ends tracking.
#     - 1 MB = 1024 x 1024 bytes.

import tracemalloc

NUMBER_OF_ORDERS = 1_000_000
MIN_AMOUNT = 1000
BYTES_IN_MB = 1024 * 1024


def total_with_list(n: int) -> tuple[int, float]:
    # Start tracking memory
    tracemalloc.start()

    # List comprehension: all 1,000,000 order amounts are stored in memory
    amounts = [i % 2000 for i in range(n)]

    # Another list comprehension: all the big amounts are stored too
    big_amounts = [amount for amount in amounts if amount > MIN_AMOUNT]
    total = sum(big_amounts)

    # Read the highest memory used, then stop tracking
    _current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return total, peak / BYTES_IN_MB


def total_with_generator(n: int) -> tuple[int, float]:
    # Start tracking memory
    tracemalloc.start()

    # Generator expression: amounts are created one by one, nothing is stored
    amounts = (i % 2000 for i in range(n))

    # Another generator expression: it pulls values from the one above
    big_amounts = (amount for amount in amounts if amount > MIN_AMOUNT)

    # sum() asks for the values one at a time and adds them up
    total = sum(big_amounts)

    # Read the highest memory used, then stop tracking
    _current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return total, peak / BYTES_IN_MB


# Run both versions with one million orders
list_total, list_peak_mb = total_with_list(NUMBER_OF_ORDERS)
generator_total, generator_peak_mb = total_with_generator(NUMBER_OF_ORDERS)

# Both ways must give exactly the same answer
if list_total != generator_total:
    raise RuntimeError("The two totals do not match")

print(f"Total revenue (amount > {MIN_AMOUNT}): {list_total}")
print(f"List comprehension peak memory  : {list_peak_mb:.2f} MB")
print(f"Generator expression peak memory: {generator_peak_mb:.4f} MB")
print(f"Memory saved by the generator   : {list_peak_mb - generator_peak_mb:.2f} MB")
