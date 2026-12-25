import time
from functools import wraps


def timer(enabled=False):
    """Декоратор для измерения времени выполнения функции."""

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not enabled:
                return func(*args, **kwargs)

            start_time = time.perf_counter()
            result = func(*args, **kwargs)
            elapsed_time = time.perf_counter() - start_time
            print(
                f"Время выполнения функции {func.__name__}: {elapsed_time:.6f} секунд"
            )
            return result

        return wrapper

    return decorator
