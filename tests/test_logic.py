import pytest

from llm_service.todo import logic, models


def test_next_id_simple():
    tasks = [models.Task(id=1, title="Test task")]
    assert logic.next_id(tasks) == 2


def test_next_id_empty_list():
    tasks = []
    assert logic.next_id(tasks) == 1


@pytest.mark.parametrize(
    "expected_task",
    [
        models.Task(id=1, title="Test task"),
        models.Task(id=1, title="Test task", priority="low"),
        models.Task(id=1, title="Test task", priority="normal"),
        models.Task(id=1, title="Test task", priority="high"),
    ],
)
def test_add_task(expected_task):
    tasks = []
    task = logic.add_task(
        tasks, title=expected_task.title, priority=expected_task.priority
    )
    assert isinstance(task, models.Task)
    assert task == expected_task
    assert tasks == [expected_task]


def test_add_task_empty_title():
    tasks = []
    with pytest.raises(ValueError, match="Задача не может иметь пустой заголовок"):
        logic.add_task(tasks, title="   ", priority="normal")


def test_add_task_invalid_priority():
    tasks = []
    with pytest.raises(ValueError, match="Приоритет может иметь следующие значения"):
        logic.add_task(tasks, title="Test task", priority="invalid")


def test_find_task_existing():
    tasks = [models.Task(id=1, title="Test task")]
    task = logic.find_task(tasks, task_id=1)
    assert isinstance(task, models.Task)
    assert task.id == 1
    assert task.title == "Test task"


def test_find_task_non_existing():
    tasks = [models.Task(id=1, title="Test task")]
    with pytest.raises(logic.TaskNotFoundError, match="нет задачи 2"):
        logic.find_task(tasks, task_id=2)


def test_mark_done():
    tasks = [models.Task(id=1, title="Test task", done=False)]
    task = logic.mark_done(tasks, task_id=1)
    assert isinstance(task, models.Task)
    assert task.done is True


def test_mark_done_non_existing():
    tasks = [models.Task(id=1, title="Test task", done=False)]
    with pytest.raises(logic.TaskNotFoundError, match="нет задачи 2"):
        logic.mark_done(tasks, task_id=2)


def test_mark_done_already_done():
    tasks = [models.Task(id=1, title="Test task", done=True)]
    task = logic.mark_done(tasks, task_id=1)
    assert isinstance(task, models.Task)
    assert task.done is True


def test_delete_task():
    tasks = [models.Task(id=1, title="Test task")]
    deleted_task = logic.delete_task(tasks, task_id=1)
    assert isinstance(deleted_task, models.Task)
    assert deleted_task.id == 1
    assert len(tasks) == 0


def test_delete_task_non_existing():
    tasks = [models.Task(id=1, title="Test task")]
    with pytest.raises(logic.TaskNotFoundError, match="нет задачи 2"):
        logic.delete_task(tasks, task_id=2)


def test_filter_tasks_all():
    tasks = [
        models.Task(id=1, title="Task 1", priority="high", done=False),
        models.Task(id=2, title="Task 2", priority="normal", done=True),
        models.Task(id=3, title="Task 3", priority="low", done=False),
    ]
    filtered_tasks = list(logic.filter_tasks(tasks, status="all"))
    assert len(filtered_tasks) == 3
    assert filtered_tasks[0].priority == "high"
    assert filtered_tasks[1].priority == "normal"
    assert filtered_tasks[2].priority == "low"


def test_filter_tasks_open():
    tasks = [
        models.Task(id=1, title="Task 1", priority="high", done=False),
        models.Task(id=2, title="Task 2", priority="normal", done=True),
        models.Task(id=3, title="Task 3", priority="low", done=False),
    ]
    filtered_tasks = list(logic.filter_tasks(tasks, status="open"))
    assert len(filtered_tasks) == 2
    assert all(not task.done for task in filtered_tasks)


def test_task_filter_generator():
    tasks = [
        models.Task(id=1, title="Task 1", priority="high", done=False),
        models.Task(id=2, title="Task 2", priority="normal", done=True),
        models.Task(id=3, title="Task 3", priority="low", done=False),
    ]
    assert list(logic.task_filter_generator(tasks)) == tasks


def test_task_filter_generator_with_empty_tasks():
    assert list(logic.task_filter_generator([])) == []


def test_filter_tasks_done():
    tasks = [
        models.Task(id=1, title="Task 1", priority="high", done=False),
        models.Task(id=2, title="Task 2", priority="normal", done=True),
        models.Task(id=3, title="Task 3", priority="low", done=False),
    ]
    filtered_tasks = list(logic.filter_tasks(tasks, status="done"))
    assert len(filtered_tasks) == 1
    assert all(task.done for task in filtered_tasks)


def test_filter_tasks_order():
    tasks = [
        models.Task(id=1, title="Task 1", priority="normal", done=False),
        models.Task(id=2, title="Task 2", priority="high", done=False),
        models.Task(id=3, title="Task 3", priority="low", done=False),
        models.Task(id=4, title="Task 4", priority="high", done=False),
    ]
    filtered_tasks = list(logic.filter_tasks(tasks, status="all"))
    assert filtered_tasks[0].priority == "high"
    assert filtered_tasks[1].priority == "high"
    assert filtered_tasks[2].priority == "normal"
    assert filtered_tasks[3].priority == "low"


def test_filter_tasks_empty():
    tasks = []
    filtered_tasks = list(logic.filter_tasks(tasks, status="all"))
    assert len(filtered_tasks) == 0


def test_filter_tasks_invalid_status():
    tasks = [
        models.Task(id=1, title="Task 1", priority="normal", done=False),
        models.Task(id=2, title="Task 2", priority="high", done=False),
    ]
    with pytest.raises(ValueError, match="Некорректный статус в фильтре: 'invalid'"):
        logic.filter_tasks(tasks, status="invalid")


def test_filter_tasks_original_list_not_modified():
    tasks = [
        models.Task(id=1, title="Task 1", priority="normal", done=False),
        models.Task(id=2, title="Task 2", priority="high", done=False),
    ]
    original_tasks_copy = tasks.copy()
    list(logic.filter_tasks(tasks, status="all"))
    assert tasks == original_tasks_copy


@pytest.mark.parametrize(
    "task, expected_formatted_task",
    [
        (
            models.Task(id=1, title="Test task", priority="high", done=False),
            "[ ] 1  (high)   Test task",
        ),
        (
            models.Task(id=2, title="Another task", priority="normal", done=True),
            "[x] 2  (normal) Another task",
        ),
        (
            models.Task(id=3, title="Low priority task", priority="low", done=False),
            "[ ] 3  (low)    Low priority task",
        ),
    ],
)
def test_format_task(task, expected_formatted_task):
    assert logic.format_task(task) == expected_formatted_task
