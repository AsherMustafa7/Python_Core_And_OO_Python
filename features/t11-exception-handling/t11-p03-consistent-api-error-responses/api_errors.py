# Problem 11.3 - Consistent API Error Responses (Hard)
#
# What we have to do:
#     A public API leaked internal database errors to clients and returned
#     inconsistent error shapes. Standardize all errors into one contract:
#         (status_code, {"error": {"code": ..., "message": ...}})
#
#     - Create AppError with subclasses UserNotFound (404) and
#       ServiceUnavailable (503).
#     - Write to_response(exc) -> (status, body).
#     - Wrap a low-level TimeoutError using "raise ServiceUnavailable(...) from exc",
#       logging the original cause internally without leaking it in the body.
#     - Unknown exceptions must return a generic 500 response.
#
#     Sample Input :
#         to_response(UserNotFound(42))
#         to_response(ServiceUnavailable("orders"))   # raised from TimeoutError
#         to_response(ValueError("db password is x"))
#     Sample Output:
#         (404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
#         (503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
#         (500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
#
# Hint:
#     - Exception chaining with "raise NewError(...) from old_err" attaches
#       old_err to new_err.__cause__ for internal logging.

import logging

logger = logging.getLogger(__name__)


class AppError(Exception):
    status_code: int = 500
    code: str = "INTERNAL"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class UserNotFound(AppError):
    status_code = 404
    code = "USER_NOT_FOUND"

    def __init__(self, user_id: int) -> None:
        super().__init__(f"User {user_id} not found")


class ServiceUnavailable(AppError):
    status_code = 503
    code = "SERVICE_UNAVAILABLE"

    def __init__(self, service_name: str) -> None:
        super().__init__(f"{service_name} is unavailable")


def call_orders_service() -> None:
    # Simulate a low-level network timeout wrapped in a clean domain error
    try:
        raise TimeoutError("orders-db socket timed out after 5s")
    except TimeoutError as exc:
        raise ServiceUnavailable("orders") from exc


def to_response(exc: Exception) -> tuple[int, dict[str, dict[str, str]]]:
    if isinstance(exc, AppError):
        # Log the hidden low-level cause internally, never send it to clients
        if exc.__cause__ is not None:
            logger.error("Wrapped internal cause: %r", exc.__cause__)
        return (exc.status_code, {"error": {"code": exc.code, "message": exc.message}})

    # Never expose internal details of unexpected exceptions (like DB passwords)
    logger.error("Unhandled internal error: %r", exc)
    return (
        500,
        {"error": {"code": "INTERNAL", "message": "Internal server error"}},
    )


# Sample runs from the problem statement
if __name__ == "__main__":
    print(to_response(UserNotFound(42)))

    try:
        call_orders_service()
    except ServiceUnavailable as err:
        print(to_response(err))

    print(to_response(ValueError("db password is x")))
