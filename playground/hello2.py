def shout(text: str) -> str:
    return text.upper() + "!"


def apply(func, value):
    return func(value)


print(apply(shout, "hello"))
handlers = {"shout": shout, "len": len}
print(handlers["len"]("token"))


# CLOSURE


def make_multiplier(n):
    def mul(x):
        return x * n

    return mul


double = make_multiplier(2)
print(double(2))

print(double.__closure__[0].cell_contents)

print("-" * 20)


def make_counter():
    count = 0

    def inc():
        nonlocal count
        count += 1
        return count

    return inc


c1, c2 = make_counter(), make_counter()
print(c1(), c1(), c2())


funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])

funcs = [lambda i=i: i for i in range(3)]
print([f() for f in funcs])


def make_counter_step(start: int = 0, step: int = 1):
    count = start

    def inc():
        nonlocal count
        count += step
        return count

    return inc


c1 = make_counter_step()
c2 = make_counter_step()
c3 = make_counter_step(5, 3)
print(c1(), c1())
print(c2(), c2())
print(c3(), c3())

import functools
import time


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.3f}s")
        return result

    return wrapper


@timer
def build_prompt(question: str, context: str) -> str:
    """Возвращает промпт"""
    time.sleep(0.01)
    return f"Context: {context}\nQuestion: {question}"


print(build_prompt("asdasda", "asdasdas"))

print(build_prompt.__name__, build_prompt.__doc__)
print("Wrapped", build_prompt.__wrapped__("x", "c"))


def retry(times=3, delay=1.0, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(**args, **kwargs)
                except exceptions as exc:
                    print(f"attempt: {attempt}, failed: {exc!r}")
                    if attempt == times:
                        raise
                    time.sleep(delay)

        return wrapper

    return decorator


# Вызов функции-генератора создает объект генератор.
# При создании генератора тело функции не выполняется.
# Тело функции начинает выполняться только при попытке получить следующий элемент генератора через next

# Вызов функции-генератора не выполняет её тело, а только создаёт объект-генератор.
# Тело начинает работать, когда у генератора просят следующее значение


def count_up(limit):
    print("start")
    n = 1
    while n <= limit:
        yield n
        n += 1
    print("done")


gen = count_up(2)
print(type(gen).__name__)

print(next(gen))
print(next(gen))

for n in count_up(2):
    print(n)

# Разница между return и yield: return завершает функцию, а yield отдаёт значение и приостанавливает.
# Обычное return в генераторе тоже допустимо, оно просто завершает его.
# «что вернёт вызов функции, внутри которой есть yield?» Ответ: генератор, и тело ещё не выполнялось.


import sys

big_list = [i * i for i in range(1_000_000)]
big_gen = (i * i for i in range(1_000_000))
print(sys.getsizeof(big_list) > 1_000_000, sys.getsizeof(big_gen))
# -> True 200
print(sum(big_gen))
# -> 333332833333500000

# Круглые скобки вместо квадратных превращают comprehension в генераторное выражение.
# Если выражение единственный аргумент функции, скобки можно не дублировать: sum(x * x for x in data)

g = count_up(3)
print(list(g))
print(list(g))

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ModelConfig:
    name: str
    temperature: float = 0.0


cfg = ModelConfig("small")


@dataclass
class Chunk:
    text: str
    source: str
    position: int = 0
    tags: list[str] = field(default_factory=list)


c = Chunk("hello", "faq.md")
print(c)
print(c == Chunk("hello", "faq.md"))


class BadChunk:
    def __init__(self, tags=[]):
        self.tags = tags


a, b = BadChunk(), BadChunk()
a.tags.append(1)
b.tags.append(2)
print(a.tags, b.tags)


class Temperature:
    def __init__(self, value):
        self._value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, v):
        if not 0 <= v <= 2:
            raise ValueError("temperature must be in [0, 2]")
        self._value = v


t = Temperature(0.5)


@dataclass(frozen=True)
class Chunk:
    text: str
    source: str
    position: int = 0
    tags: list[str] = field(default_factory=list)

    @property
    def word_count(self) -> int:
        return len(self.text.strip().split())

    def add_tag(self, tag):
        if not tag:
            return

        self.tags.append(tag)


c = Chunk("  asdasd asdasd asdad  ", "asdasdasd")
print(c.word_count)
c.add_tag("tag")
print(c.tags)


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        print("exit, exception:", exc_type.__name__ if exc_type else None)
        return False


with Timer() as timer:
    time.sleep(0.01)
print(timer.elapsed > 0.009)
print(timer)

from contextlib import contextmanager


@contextmanager
def collect_errors(errors, exceptions=(ValueError,)):
    try:
        yield
    except exceptions as exc:
        errors.append(f"{type(exc).__name__}: {exc}")


def mask_secret(value, visible: int = 3) -> str:
    if not value:
        return "<not set>"
    breakpoint()
    if len(value) <= visible * 2:
        return "***"
    return value[:visible] + "***"


print(mask_secret("sk-abcdef123456"))
