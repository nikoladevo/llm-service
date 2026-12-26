"""Модели проекта"""

from dataclasses import dataclass


@dataclass
class Task:
    PRIORITY_DEFAULT = "normal"

    id: int
    title: str
    done: bool = False
    priority: str = PRIORITY_DEFAULT

    @staticmethod
    def from_dict(data: dict) -> "Task":
        return Task(
            id=int(data.get("id", 1)),
            title=str(data.get("title")),
            priority=str(data.get("priority", Task.PRIORITY_DEFAULT)),
            done=bool(data.get("done")),
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "done": self.done,
            "priority": self.priority,
        }
