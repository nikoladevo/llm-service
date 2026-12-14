"""Чистая логика трекера: никаких print, input и работы с файлами."""

PRIORITIES = ("low", "normal", "high")


class TaskNotFoundError(Exception):
    """Задачи с таким номером нет."""


def next_id(tasks: list[dict]) -> int:
    """Следующий номер: максимальный id + 1, для пустого списка 1."""
    if not tasks:
        return 1
    return max([task.get("id", 0) for task in tasks]) + 1


def add_task(tasks: list[dict], title: str, priority: str = "normal") -> dict:
    """Добавить задачу в список и вернуть её.

    Пустой заголовок (после очистки пробелов) или неизвестный priority это
    ValueError с понятным сообщением.
    """
    title = title.strip()
    if not title:
        raise ValueError(f"Некорректный title: {title!r}")
    if not priority in PRIORITIES:
        raise ValueError(f"Приоритет может иметь следующие значения: {PRIORITIES!r}")

    id = next_id(tasks)
    new_task = {"id": id, "title": title, "priority": priority, "done": False}
    tasks.append(new_task)
    return new_task


def find_task(tasks: list[dict], task_id: int) -> dict:
    """Вернуть задачу по номеру или бросить TaskNotFoundError."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise TaskNotFoundError(f"Задача с ID={task_id} не найдена")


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
