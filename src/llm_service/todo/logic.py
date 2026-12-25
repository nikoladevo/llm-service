"""Чистая логика трекера: никаких print, input и работы с файлами."""

import json

from dataclasses import dataclass


PRIORITIES = ("low", "normal", "high")
PRIORITY_ORDER = {"high": 0, "normal": 1, "low": 2}
TASK_STATUSES = ("all", "open", "done")


@dataclass
class Task:
    id: int
    title: str
    done: bool = False
    priority: int = 2

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "done": self.done,
            "priority": self.priority,
        }

    def from_dict(self, data: dict) -> str:
        task = Task(id=int(data["id"]), title=data["title"])
        done, priority = data.get("done"), data.get("priority")
        if done:
            task.done = bool(done)
        if priority:
            task.priority = int(priority)
        return task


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
        raise ValueError("Задача не может иметь пустой заголовок")
    if priority not in PRIORITIES:
        raise ValueError(f"Приоритет может иметь следующие значения: {PRIORITIES!r}")

    new_task = Task(
        id=next_id(tasks),
        title=title,
        priority=priority,
    )
    tasks.append(new_task.to_dict())
    return new_task


def find_task(tasks: list[dict], task_id: int) -> dict:
    """Вернуть задачу по номеру или бросить TaskNotFoundError."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise TaskNotFoundError(f"нет задачи {task_id}")


def mark_done(tasks: list[dict], task_id: int) -> dict:
    """Отметить задачу выполненной и вернуть её."""
    task = find_task(tasks, task_id)
    task["done"] = True
    return task


def delete_task(tasks: list[dict], task_id: int) -> dict:
    """Удалить задачу из списка и вернуть удалённую."""
    task = find_task(tasks, task_id)
    tasks.remove(task)
    return task


def filter_tasks(tasks: list[dict], status: str = "all") -> list[dict]:
    """Вернуть задачи со статусом "all", "open" или "done".

    Порядок: сначала приоритет high, потом normal, потом low; внутри
    приоритета по возрастанию id. Исходный список не менять.
    """
    if status not in TASK_STATUSES:
        raise ValueError(f"Некорректный статус в фильтре: {status!r}")
    ordered_tasks = sorted(
        tasks, key=lambda item: (PRIORITY_ORDER[item["priority"]], item["id"])
    )
    if status == "all":
        return ordered_tasks
    is_done = status == "done"
    return [task for task in ordered_tasks if task["done"] == is_done]


def format_task(task: dict) -> str:
    """Строка для печати вида "[x] 1 (high)   Заголовок"."""
    checkbox = "[x]" if task["done"] else "[ ]"
    priority_str = f"({task['priority']})"
    return f"{checkbox} {task['id']:<2} {priority_str:<8} {task['title']}"
