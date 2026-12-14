"""Чтение и запись списка задач в JSON-файл."""

from pathlib import Path


class StorageError(Exception):
    """Файл с задачами не удалось прочитать."""


def load_tasks(path: Path) -> list[dict]:
    """Прочитать задачи.

    Нет файла или файл пустой: пустой список. Битый JSON или не список:
    StorageError, в сообщении которого есть имя файла.
    """
    raise NotImplementedError


def save_tasks(path: Path, tasks: list[dict]) -> None:
    """Записать задачи в файл (UTF-8, кириллица читаемая, отступ 2)."""
    raise NotImplementedError
