"""Чистая логика трекера: никаких print, input и работы с файлами."""

from collections.abc import Iterator

from llm_service.todo import config, models, utils

PRIORITIES = ("low", "normal", "high")
PRIORITY_ORDER = {"high": 0, "normal": 1, "low": 2}
TASK_STATUSES = ("all", "open", "done")


class TaskNotFoundError(Exception):
    """Задачи с таким номером нет."""


def next_id(tasks: list[models.Task]) -> int:
    """Следующий номер: максимальный id + 1, для пустого списка 1."""
    if not tasks:
        return 1
    return max(task.id for task in tasks) + 1


@utils.timer(enabled=config.DEBUG)
def add_task(
    tasks: list[models.Task], title: str, priority: str = "normal"
) -> models.Task:
    """Добавить задачу в список и вернуть её.

    Пустой заголовок (после очистки пробелов) или неизвестный priority это
    ValueError с понятным сообщением.
    """
    title = title.strip()
    if not title:
        raise ValueError("Задача не может иметь пустой заголовок")
    if priority not in PRIORITIES:
        raise ValueError(f"Приоритет может иметь следующие значения: {PRIORITIES!r}")

    new_task = models.Task(
        id=next_id(tasks),
        title=title,
        priority=priority,
    )
    tasks.append(new_task)
    return new_task


def find_task(tasks: list[models.Task], task_id: int) -> models.Task:
    """Вернуть задачу по номеру или бросить TaskNotFoundError."""
    for task in tasks:
        if task.id == task_id:
            return task
    raise TaskNotFoundError(f"нет задачи {task_id}")


def mark_done(tasks: list[models.Task], task_id: int) -> models.Task:
    """Отметить задачу выполненной и вернуть её."""
    task = find_task(tasks, task_id)
    task.done = True
    return task


def delete_task(tasks: list[models.Task], task_id: int) -> models.Task:
    """Удалить задачу из списка и вернуть удалённую."""
    task = find_task(tasks, task_id)
    tasks.remove(task)
    return task


@utils.timer(enabled=config.DEBUG)
def filter_tasks(
    tasks: list[models.Task], status: str = "all"
) -> Iterator[models.Task]:
    """Вернуть задачи со статусом "all", "open" или "done".

    Порядок: сначала приоритет high, потом normal, потом low; внутри
    приоритета по возрастанию id. Исходный список не менять.
    """
    if status not in TASK_STATUSES:
        raise ValueError(f"Некорректный статус в фильтре: {status!r}")
    ordered_tasks = sorted(
        tasks, key=lambda item: (PRIORITY_ORDER[item.priority], item.id)
    )
    return task_filter_generator(ordered_tasks, status)


def task_filter_generator(
    tasks: list[models.Task], status: str = "all"
) -> Iterator[models.Task]:
    """Генератор для фильтрации задач по статусу."""
    if status == "all":
        yield from tasks
        return
    is_done = status == "done"
    yield from (task for task in tasks if task.done == is_done)


def format_task(task: models.Task) -> str:
    """Строка для печати вида "[x] 1 (high)   Заголовок"."""
    checkbox = "[x]" if task.done else "[ ]"
    priority_str = f"({task.priority})"
    return f"{checkbox} {task.id:<2} {priority_str:<8} {task.title}"
