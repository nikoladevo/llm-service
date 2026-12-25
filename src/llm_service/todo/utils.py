"""Различные функции, используемые в проекте"""

import time
from collections.abc import Callable
from functools import wraps


def timer(func: Callable) -> Callable:
    """Декоратор для измерения времени выполнения функции."""

    @wraps(func)
    def wrapper(*args: tuple, **kwargs: dict) -> Callable:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_time = time.perf_counter() - start_time
        print(f"Время выполнения функции {func.__name__}: {elapsed_time:.6f} секунд")
        return result

    return wrapper


def retry(
    times: int = 5, delay: int = 1, exceptions: tuple[type[Exception]] = (Exception,)
) -> Callable:
    """Декоратор для повторной попытки вызова функции"""

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: tuple, **kwargs: dict) -> Callable:
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    print(f"attempt {attempt}/{times}..., error: {exc!r}")
                    if attempt == times:
                        raise
                    time.sleep(delay)

        return wrapper

    return decorator
