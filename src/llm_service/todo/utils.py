"""Различные функции, используемые в проекте"""

import time
from collections.abc import Callable
from functools import wraps
from typing import Any


def timer(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор для измерения времени выполнения функции."""

    @wraps(func)
    def wrapper(*args: tuple, **kwargs: dict) -> Callable[..., Any]:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_time = time.perf_counter() - start_time
        print(f"Время выполнения функции {func.__name__}: {elapsed_time:.6f} секунд")
        return result

    return wrapper


def retry(
    times: int = 5, delay: int = 1, exceptions: tuple[type[Exception]] = (Exception,)
) -> Callable[..., Any]:
    """Декоратор для повторной попытки вызова функции"""

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: tuple, **kwargs: dict):
            times_count = times if times and times > 0 else 1
            for attempt in range(1, times_count + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    print(f"attempt {attempt}/{times_count}..., error: {exc!r}")
                    if attempt == times_count:
                        raise
                    time.sleep(delay)

        return wrapper

    return decorator
