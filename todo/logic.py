"""Чистая логика трекера: никаких print, input и работы с файлами."""

PRIORITIES = ("low", "normal", "high")


class TaskNotFoundError(Exception):
    """Задачи с таким номером нет."""


def next_id(tasks: list[dict]) -> int:
    """Следующий номер: максимальный id + 1, для пустого списка 1."""
    raise NotImplementedError


def add_task(tasks: list[dict], title: str, priority: str = "normal") -> dict:
    """Добавить задачу в список и вернуть её.

    Пустой заголовок (после очистки пробелов) или неизвестный priority это
    ValueError с понятным сообщением.
    """
    raise NotImplementedError


def find_task(tasks: list[dict], task_id: int) -> dict:
    """Вернуть задачу по номеру или бросить TaskNotFoundError."""
    raise NotImplementedError


def mark_done(tasks: list[dict], task_id: int) -> dict:
    """Отметить задачу выполненной и вернуть её."""
    raise NotImplementedError


def delete_task(tasks: list[dict], task_id: int) -> dict:
    """Удалить задачу из списка и вернуть удалённую."""
    raise NotImplementedError


def filter_tasks(tasks: list[dict], status: str = "all") -> list[dict]:
    """Вернуть задачи со статусом "all", "open" или "done".

    Порядок: сначала приоритет high, потом normal, потом low; внутри
    приоритета по возрастанию id. Исходный список не менять.
    """
    raise NotImplementedError


def format_task(task: dict) -> str:
    """Строка для печати вида "[x] 1 (high)   Заголовок"."""
    raise NotImplementedError
