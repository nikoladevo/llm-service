import argparse
import os
from pathlib import Path

from dotenv import load_dotenv

from llm_service.todo import logic, storage, config

load_dotenv()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="Трекер задач")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="добавить задачу")
    add.add_argument("title", help="текст задачи")
    add.add_argument("--priority", choices=["low", "normal", "high"], default="normal")

    show = sub.add_parser("list", help="показать задачи")
    show.add_argument("--status", choices=["all", "open", "done"], default="all")

    for name in ("done", "delete"):
        cmd = sub.add_parser(name, help=f"{name}: по номеру задачи")
        cmd.add_argument("task_id", type=int)
    return parser


def main(argv: list[str] | None = None) -> int:
    """Выполнить команду. Возвращает код выхода: 0 успех, 1 ошибка."""
    args = build_parser().parse_args(argv)
    try:
        task_storage = storage.TaskStorage(path=config.DATA_FILE)
        tasks = task_storage.load()
        if args.command == "add":
            task = logic.add_task(tasks, args.title, args.priority)
            task_storage.save(tasks)
            print(f"Добавлена задача {task['id']}: {task['title']}")
        elif args.command == "list":
            if not tasks:
                print("Задач нет")
            else:
                filtered_tasks = logic.filter_tasks(tasks, status=args.status)
                for task in filtered_tasks:
                    print(logic.format_task(task))
        elif args.command == "done":
            updated_task = logic.mark_done(tasks, task_id=args.task_id)
            task_storage.save(tasks)
            print(f"Задача {updated_task['id']} выполнена")
        elif args.command == "delete":
            deleted_task = logic.delete_task(tasks, task_id=args.task_id)
            task_storage.save(tasks)
            print(f"Задача {deleted_task['id']} удалена")
    except (storage.StorageError, logic.TaskNotFoundError, ValueError) as error:
        print(error)
        return 1

    return 0
