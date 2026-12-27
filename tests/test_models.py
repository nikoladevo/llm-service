from llm_service.todo import models


def test_to_dict():
    task = models.Task(id=1, title="Test task", priority="high", done=False)
    expected_dict = {
        "id": 1,
        "title": "Test task",
        "priority": "high",
        "done": False,
    }
    assert task.to_dict() == expected_dict


def test_from_dict():
    data = {
        "id": 1,
        "title": "Test task",
        "priority": "high",
        "done": False,
    }
    task = models.Task.from_dict(data)
    assert isinstance(task, models.Task)
    assert task.id == 1
    assert task.title == "Test task"
    assert task.priority == "high"
    assert task.done is False


def test_task_roundtrip():
    task = models.Task(id=1, title="Test task", priority="high", done=False)
    assert models.Task.from_dict(task.to_dict()) == task
