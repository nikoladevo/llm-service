import json

import pytest

from llm_service.todo import storage, models


TEST_TASK_DATA = {
    "id": 1,
    "title": "Test task",
    "priority": "high",
    "done": True,
}

TEST_FIXTURE_FILENAME = "test_tasks.json"


@pytest.fixture
def valid_file(tmp_path):
    path = tmp_path / TEST_FIXTURE_FILENAME
    path.write_text(json.dumps([TEST_TASK_DATA]))
    return path


@pytest.fixture
def empty_file(tmp_path):
    path = tmp_path / TEST_FIXTURE_FILENAME
    path.write_text(json.dumps([]))
    return path


@pytest.fixture
def damaged_file(tmp_path):
    path = tmp_path / TEST_FIXTURE_FILENAME
    path.write_text("{invalid json}")
    return path


def test_load_tasks_storage_valid_file(valid_file):
    tasks = storage.TaskStorage(valid_file).load()
    assert tasks == [models.Task.from_dict(TEST_TASK_DATA)]


def test_load_tasks_storage_empty_file(empty_file):
    tasks = storage.TaskStorage(empty_file).load()
    assert tasks == []


def test_load_tasks_storage_damaged_file(damaged_file):
    with pytest.raises(
        storage.StorageError, match=f"Файл {TEST_FIXTURE_FILENAME} повреждён"
    ):
        storage.TaskStorage(damaged_file).load()


def test_load_tasks_storage_file_not_found(tmp_path):
    path = tmp_path / "non_existent_file.json"
    tasks = storage.TaskStorage(path).load()
    assert tasks == []


def test_save_tasks_storage(tmp_path):
    path = tmp_path / TEST_FIXTURE_FILENAME
    tasks = [models.Task.from_dict(TEST_TASK_DATA)]
    storage.TaskStorage(path).save(tasks)
    with open(path, "r", encoding="utf-8") as f:
        loaded_data = json.load(f)
    assert loaded_data == [TEST_TASK_DATA]


def test_save_and_load_tasks_storage(tmp_path):
    path = tmp_path / TEST_FIXTURE_FILENAME
    tasks_to_save = [models.Task.from_dict(TEST_TASK_DATA)]
    storage.TaskStorage(path).save(tasks_to_save)
    loaded_tasks = storage.TaskStorage(path).load()
    assert loaded_tasks == tasks_to_save
