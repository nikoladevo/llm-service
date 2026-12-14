import argparse

from pathlib import Path
from todo import logic, storage

DATA_FILE = Path(__file__).parent / "tasks.json"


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
        tasks = storage.load_tasks(DATA_FILE)
        if args.command == "add":
            task = logic.add_task(tasks, args.title, args.priority)
            storage.save_tasks(DATA_FILE, tasks)
            print(f"Добавлена задача {task['id']}: {task['title']}")
        if args.command == "list":
            for task in tasks:
                print(logic.format_task(task))
        # дальше по args.command: add, list, done, delete
        # (изменения сохраняй через storage.save_tasks)
        ...
    except storage.StorageError as error:
        print(f"Ошибка: {error}")
        return 1
    # здесь же понятные сообщения для TaskNotFoundError и ValueError
    return 0
