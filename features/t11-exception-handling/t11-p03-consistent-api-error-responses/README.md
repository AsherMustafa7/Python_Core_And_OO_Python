# Consistent API Error Responses

## Problem Overview

A public API maps domain exceptions (`UserNotFound` → 404, `ServiceUnavailable` → 503) into one consistent JSON error shape, chains low-level errors with `raise ... from exc` for internal logging, and hides unknown errors behind a generic `500` response.

## Sample Run

```powershell
uv run python features\t11-exception-handling\t11-p03-consistent-api-error-responses\api_errors.py
```

```text
(404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
(503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
(500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
```

## Code Quality Checks

```powershell
uv run ruff check features\t11-exception-handling\t11-p03-consistent-api-error-responses
uv run mypy features\t11-exception-handling\t11-p03-consistent-api-error-responses\api_errors.py
```

## Industry Relevance

Structured exception hierarchies and `raise ... from` prevent leaking secrets or stack traces while preserving full debugging context in server logs.
