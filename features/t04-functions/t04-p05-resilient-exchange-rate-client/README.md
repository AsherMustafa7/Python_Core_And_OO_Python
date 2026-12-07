# Resilient Exchange-Rate Client with Retry and Cache Decorators

## Problem Overview

A fintech app calls a flaky third-party exchange-rate API. To stay reliable and avoid paying for duplicate API calls, it must:

1. Retry temporary failures up to 3 times.
2. Cache successful responses for 60 seconds.

The objective is to implement `@retry(times=3)` and `@ttl_cache(seconds=60)` decorators using **closures** and `functools.wraps`, with injectable `clock_fn` and `sleep_fn` functions so the behavior can be verified instantly without waiting.

## Requirements

Implement the following decorators:

```python
retry(times: int = 3, sleep_fn: Callable[[float], None] = time.sleep)
ttl_cache(seconds: float = 60, clock_fn: Callable[[], float] = time.monotonic)
```

The program should:

- Retry `ConnectionError` / `TimeoutError` up to `times` attempts, printing each failed attempt.
- Cache results per currency for `seconds` seconds, printing `cache hit` on fresh cache hits.
- Preserve function metadata with `@functools.wraps`.
- Count the real calls reaching the underlying `get_rate` function.

## Implementation

### Input

```python
# underlying get_rate("USD") fails twice, then returns 83.2
get_rate("USD")
# 10 seconds later
get_rate("USD")
```

### Expected Output

```text
attempt 1 failed
attempt 2 failed
83.2
cache hit
83.2
underlying calls = 3
```

### Why `@ttl_cache` Goes Above `@retry`

```python
@ttl_cache(seconds=60, clock_fn=fake_clock)
@retry(times=3, sleep_fn=fake_sleep)
def get_rate(currency: str) -> float: ...
```

Because `@ttl_cache` is on the outside, a cache hit returns immediately without ever invoking `@retry` or calling the underlying API.

## Concepts Practised

- **Decorators with Arguments:** Three-level functions (`outer -> decorator -> wrapper`).
- **Closures:** Storing the `cache` dictionary inside `ttl_cache`.
- **functools.wraps:** Preserving the wrapped function's name and metadata.
- **Dependency Injection:** Passing `fake_clock` and `fake_sleep` so time-based logic runs instantly.
- **Stacking Decorators:** Ordering `@ttl_cache` and `@retry` intentionally.

## Running the Program

From the repository root:

```powershell
uv run python features\t04-functions\t04-p05-resilient-exchange-rate-client\exchange_rate_client.py
```

## Code Quality Checks

```powershell
uv run ruff check features\t04-functions\t04-p05-resilient-exchange-rate-client
uv run mypy features\t04-functions\t04-p05-resilient-exchange-rate-client\exchange_rate_client.py
```

## Industry Relevance

Retries and TTL caches are standard patterns in production microservices, API clients and fintech backends to handle transient network errors and reduce external API costs.
