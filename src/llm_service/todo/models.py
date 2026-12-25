from dataclasses import dataclass


@dataclass
class Task:
    id: int
    title: str
    done: bool = False
    priority: int = 2

    @staticmethod
    def from_dict(data: dict) -> str:
        return Task(
            id=data.get("id"),
            title=data.get("title"),
            priority=data.get("priority"),
            done=data.get("done"),
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "done": self.done,
            "priority": self.priority,
        }
