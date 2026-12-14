"""Чтение и запись списка задач в JSON-файл."""

import json
from pathlib import Path


class StorageError(Exception):
    """Файл с задачами не удалось прочитать."""


def load_tasks(path: Path) -> list[dict]:
    """Прочитать задачи.

    Нет файла или файл пустой: пустой список. Битый JSON или не список:
    StorageError, в сообщении которого есть имя файла.
    """
    try:
        with open(path, encoding="utf-8") as file:
            data_raw = file.read().strip()
    except FileNotFoundError:
        return []
    if not data_raw:
        return []

    error_message = f"Файл {path.name} повреждён"
    try:
        tasks = json.loads(data_raw)
    except json.JSONDecodeError:
        raise StorageError(error_message) from None

    if not isinstance(tasks, list):
        raise StorageError(error_message)
    return tasks


def save_tasks(path: Path, tasks: list[dict]) -> None:
    """Записать задачи в файл (UTF-8, кириллица читаемая, отступ 2)."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)
