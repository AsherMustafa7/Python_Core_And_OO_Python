# Problem 4.5 - Resilient Exchange-Rate Client with Retry and Cache Decorators (Hard)
#
# What we have to do:
#     A fintech app calls a flaky exchange-rate API. It must:
#         1. Retry temporary failures (up to "times" attempts).
#         2. Cache successful answers for 60 seconds so we do not pay for
#            repeated API calls.
#
#     Implement two decorators using closures and functools.wraps:
#         - @retry(times=3)
#         - @ttl_cache(seconds=60)
#     Allow injecting custom clock and sleep functions so we can run and
#     verify the behavior without really waiting 60 seconds.
#     Count how many real calls reach the underlying function.
#
#     Sample Input :
#         # underlying get_rate("USD") fails twice, then returns 83.2
#         get_rate("USD")
#         get_rate("USD")   # 10 seconds later
#     Sample Output:
#         attempt 1 failed
#         attempt 2 failed
#         83.2
#         cache hit
#         83.2
#         underlying calls = 3
#
# Hint:
#     - A decorator with arguments has three levels of functions:
#           outer(config) -> decorator(func) -> wrapper(arg)
#     - Use @functools.wraps(func) on wrapper so it keeps the original
#       function's name.
#     - Put @ttl_cache ABOVE @retry so a cache hit skips calling retry and
#       the API completely.
#     - Store cached entries as currency -> (value, saved_time). A cached
#       value is still valid while (now - saved_time) < seconds.

import functools
import time
from collections.abc import Callable

# Type alias for our exchange-rate lookup function: currency -> rate
RateFunc = Callable[[str], float]


def retry(
    times: int = 3,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> Callable[[RateFunc], RateFunc]:
    # Decorator that retries a failing function up to "times" attempts
    def decorator(func: RateFunc) -> RateFunc:
        @functools.wraps(func)
        def wrapper(currency: str) -> float:
            last_error: Exception | None = None

            for attempt in range(1, times + 1):
                try:
                    return func(currency)
                except (ConnectionError, TimeoutError) as error:
                    print(f"attempt {attempt} failed")
                    last_error = error
                    # Wait briefly before the next retry (except after last try)
                    if attempt < times:
                        sleep_fn(0.1)

            # All attempts failed, so re-raise the last error
            if last_error is not None:
                raise last_error
            raise RuntimeError("retry failed without an exception")

        return wrapper

    return decorator


def ttl_cache(
    seconds: float = 60,
    clock_fn: Callable[[], float] = time.monotonic,
) -> Callable[[RateFunc], RateFunc]:
    # Decorator that caches results for "seconds" seconds
    def decorator(func: RateFunc) -> RateFunc:
        # Cache stores: currency -> (rate, timestamp_when_saved)
        cache: dict[str, tuple[float, float]] = {}

        @functools.wraps(func)
        def wrapper(currency: str) -> float:
            now = clock_fn()

            # Check if we already have a fresh answer in the cache
            if currency in cache:
                cached_value, saved_at = cache[currency]
                if now - saved_at < seconds:
                    print("cache hit")
                    return cached_value

            # Cache miss or expired: call the real function and save the result
            result = func(currency)
            cache[currency] = (result, now)
            return result

        return wrapper

    return decorator


# ----- Demo using a fake clock and a no-op sleep so it runs instantly -----

# Fake clock stored in a list so inner functions can read and update it
current_time = [0.0]


def fake_clock() -> float:
    return current_time[0]


def fake_sleep(seconds: float) -> None:
    # Do nothing during the demo instead of actually pausing
    _ = seconds


# Track how many times the real underlying function is called
underlying_calls = 0


# ttl_cache is on the outside so cache hits never trigger retries
@ttl_cache(seconds=60, clock_fn=fake_clock)
@retry(times=3, sleep_fn=fake_sleep)
def get_rate(currency: str) -> float:
    global underlying_calls
    underlying_calls += 1

    # Fail on the first 2 real calls to simulate a flaky API
    if underlying_calls <= 2:
        raise ConnectionError(f"Temporary API error for {currency}")

    return 83.2


# First call: fails twice, succeeds on the 3rd attempt, and caches 83.2
print(get_rate("USD"))

# Move the fake clock forward by 10 seconds (still inside the 60s cache)
current_time[0] += 10.0

# Second call: served straight from the cache
print(get_rate("USD"))

print(f"underlying calls = {underlying_calls}")
