# Как пользоваться todo

## Все задачи
```bash
# Все задачи
uv run python -m todo list

# Открытые задачи
uv run python -m todo list --status open

# Сделанные задачи
uv run python -m todo list --status done

# Допустимые значения status: all, open, done
# По умолчанию (без указания status): all
# Задачи отсортированы по приоритету и по номеру 
# в рамках приоритета
```
Пример вывода:
```
[ ] 1  (high)   Прочитать урок 1.6
[ ] 2  (normal) Написать README
[x] 10 (low)    Сделать коммит
```
[ ] - Задача открыта,
[x] - Задача выполнена

## Добавление задачи
```bash
uv run python -m todo add "Прочитать урок 1.6" --priority high

# Допустимые значения priority: low, normal, high
# По умолчанию (без указания priority) normal
```

## Выполнить задачу 
```bash
uv run python -m todo done 1
# 1 - номер задачи, берётся из списка
```

## Удалить задачу
```bash
uv run python -m todo delete 1
# 1 - номер задачи, берётся из списка
```

## Помощь
```bash

# Общая справка
uv run python -m todo -h

# Справка по конкретной команде (add, list, done, delete)
uv run python -m todo -h add
```

## Для разработчиков
1) Программа хранит задачи в файле tasks.json в папке проекта todo
2) Проверка качества после изменения кода
```bash
uv run ruff check todo
uv run mypy todo
```
