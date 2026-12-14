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
            if not tasks:
                print("Задач нет")
            else:
                filtered_tasks = logic.filter_tasks(tasks, status=args.status)
                for task in filtered_tasks:
                    print(logic.format_task(task))
        if args.command == "done":
            task = logic.find_task(tasks, task_id=args.task_id)
            updated_task = logic.mark_done(tasks, task_id=task["id"])
            storage.save_tasks(DATA_FILE, tasks)
            print(f"Задача {updated_task['id']} выполнена")
        if args.command == "delete":
            task = logic.find_task(tasks, task_id=args.task_id)
            deleted_task = logic.delete_task(tasks, task_id=task["id"])
            storage.save_tasks(DATA_FILE, tasks)
            print(f"Задача {deleted_task['id']} удалена")
    except storage.StorageError as error:
        print(
            f"Ошибка: {error}, попробуйте удалить файл {DATA_FILE} и запустить заново"
        )
        return 1
    except logic.TaskNotFoundError:
        print(f"нет задачи {args.task_id}")
        return 1
    except ValueError as error:
        print(f"Ошибка: {error}")

    return 0
