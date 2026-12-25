"""Чтение и запись списка задач в JSON-файл."""

import json
from pathlib import Path

from llm_service.todo import logic


class StorageError(Exception):
    """Файл с задачами не удалось прочитать."""


class TaskStorage:
    def __init__(self, path: Path):
        self._path = path

    def load(self) -> list[logic.Task]:
        """Прочитать задачи.

        Нет файла или файл пустой: пустой список. Битый JSON или не список:
        StorageError, в сообщении которого есть имя файла.
        """
        try:
            with open(self._path, encoding="utf-8") as file:
                data_raw = file.read().strip()
        except FileNotFoundError:
            return []
        if not data_raw:
            return []

        error_message = f"Файл {self._path.name} повреждён"
        try:
            tasks = json.loads(data_raw)
        except json.JSONDecodeError:
            raise StorageError(error_message) from None

        if not isinstance(tasks, list):
            raise StorageError(error_message)
        return [logic.from_dict(item) for item in tasks]

    def save(self, tasks: list[logic.Task]) -> None:
        """Записать задачи в файл (UTF-8, кириллица читаемая, отступ 2)."""
        with open(self._path, "w", encoding="utf-8") as file:
            tasks_dict = [logic.to_dict(task) for task in tasks]
            json.dump(tasks_dict, file, ensure_ascii=False, indent=2)
