import csv
import json
from pathlib import Path

folder = Path(__file__).parent.parent / "playground" / "out"
folder.mkdir(parents=True, exist_ok=True)

tasks = [
    {"id": 1, "title": "Task1", "done": False},
    {"id": 2, "title": "Task2", "done": True},
]

tasks_path = folder / "tasks.json"
damaged_tasks_path = folder / "damaged_tasks.json"
empty_tasks_path = folder / "empty_tasks.json"

tasks_path.write_text(json.dumps(tasks, ensure_ascii=False, indent=2))
damaged_tasks_path.write_text("sdasdsdasdasd")
empty_tasks_path.write_text("")

data = json.loads(tasks_path.read_text(encoding="utf-8"))

print(data)
print("Dumped tasks == loaded tasks: ", tasks == data)


def load_tasks(path: Path) -> list:
    result = []
    try:
        with open(path, encoding="utf-8") as file:
            json_data = file.read()
    except FileNotFoundError:
        return result

    try:
        data = json.loads(json_data)
    except json.JSONDecodeError:
        raise ValueError(f"Invalid json data {path.name}") from None

    if not isinstance(data, list):
        raise TypeError(f"Expect list type in JSON data {path.name}")
    return data


# Missing JSON file
load_tasks(folder / "missing.json")

# Empty JSON data
try:
    load_tasks(empty_tasks_path)
except ValueError as error:
    print(f"Error: {error!r}")

# Damaged JSON data
try:
    load_tasks(damaged_tasks_path)
except ValueError as error:
    print(f"Error: {error!r}")

scores_path = folder / "scores.csv"

csv_data = []
with open(scores_path, encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        doc = row["doc"].strip()
        score = row["score"].strip()
        if not doc or not score:
            continue
        try:
            score = float(score)
        except ValueError:
            continue

        csv_data.append({"doc": doc, "score": score})
print(f"CSV data: {csv_data}")
