import io
import os
import sys

from dotenv import load_dotenv
from pathlib import Path
from collections import defaultdict

load_dotenv()

print("Привет, llm-service!")
print("Python:", sys.version_info.major, sys.version_info.minor)
print("APP_ENV =", os.getenv("APP_ENV", "не задано"))
print("GREETING =", os.getenv("GREETING"))

MAX_TOKENS = 4096
tokens = 120
price_per_1k = 0.002
model_name = "demo-model"
is_streaming = False

tokens += 1
tokens = tokens + 1

print(tokens, price_per_1k, model_name, is_streaming, MAX_TOKENS)

width, height = 1024, 768
a = b = 0
width, height = height, width
print(width, height, a, b)

x = 42
print(type(x))
x = "сорок два"
print(type(x))

print(7 / 2, 6 / 3)
print(7 // 2, -7 // 2)  # округляется в МЕНЬШУЮ сторону! 7 // 2 = 3, а - 7 // 2 = -4 !
print(7 % 2, -7 % 3)
print(0.1 + 0.2)  # != 0.3 !!!
print(round(0.1 + 0.2, 2) == 0.3)

n_items = 100
batch_size = 32

full, rest = divmod(n_items, batch_size)
print(full, rest)

n_batches = (n_items + batch_size - 1) // batch_size
print(n_batches)

answer = None
print(answer is None, answer == "")

question = "Что такое токен?"
quote = 'Он сказал: "привет"'
long_prompt = """Ты помощник.
Отвечай кратко."""

print(question)
print(quote)
print(long_prompt)
print(len(long_prompt))

greeting = "Привет, " + "мир"
line = "-" * 10
print(greeting)
print(line)
print("мир" in greeting, "Мир" in greeting)

word = "embedding"  # immutable!
print(word[0], word[-1])
print(word[0:5], word[:5], word[5:])

word = "E" + word[1:]
print(word)

raw = "  Привет,  Мир! \n"

print(repr(raw.strip()))
print(raw.lower().strip())
print("a,b,c".split(","))
print("один два  три".split())
print("-".join(["2024", "05", "17"]))
print("cat sat".replace("cat", "dog"))
print("report.pdf".endswith(".pdf"), "report.pdf".startswith("rep"))
print("banana".count("an"), "banana".find("na"), "banana".find("xxx"))

messy = "  Раскажи      про\n\nтокены"
print(repr(" ".join(messy.split())))

model = "demo-model"
tokens = 1500
price_per_1k = 0.002
cost = tokens / 1000 * price_per_1k

print(f"Модель: {model}: {tokens} токенов")
print(f"Стоимость: {cost}")
print(f"Стоимость: {tokens:.4f} USD")
print(f"Токенов: {tokens:,}")
print(f"{tokens * 2 = }")

x = 42
ratio = 0.256
print(f"[{x:05d}] [{x:>6}] [{x:<6}] {ratio:.1%}")
print(f"{'sdfsdf'.upper()}")

context = "Токен это единица текста, которую обрабатывает модель."
question = "Что такое токен?"

prompt = f"""Ответь, используя только контекст.

Контекст:
{context}

Вопрос: {question}"""

print(prompt)

print("a", "b", "c")
print("a", "b", "c", sep="-")
print("без перевода строки", end=" | ")
print("продолжение")

age = int("30")
price = float("0.002")
label = str(42)
print(age + 1, price * 2, label + "!")
print(int(3.9), int(-3.9), float(7))

print(bool(""), bool(" "), bool(0), bool("0"), bool(None))


def batches_needed(n_items: int, batch_size: int) -> int:
    if batch_size == 0:
        return 0
    return (n_items + batch_size - 1) // batch_size


print(batches_needed(100, 32))
print(batches_needed(64, 32))
print(batches_needed(0, 32))
print(batches_needed(0, 0))


def parse_amount(text: str) -> float:
    prepared_text = text.replace(",", "").strip()
    return float(prepared_text)


print(parse_amount("42"))
print(parse_amount(" 1,250.75 "))


def build_prompt(context: str, question: str) -> str:
    return "\n".join(
        [
            "Ответь, используя только контекст.\n",
            "Контекст:",
            context.strip(),
            f"\nВопрос: {question.strip()}",
        ]
    )
    # result = "Ответь, используя только контекст.\n\n"
    # result += "Контекст:\n"
    # result += context.strip() + "\n\n"
    # result += f"Вопрос: {question.strip()}"
    # return result


print(build_prompt("   asdsdasd asdasd\n\n    ", "  \nasdadasdasd "))

tokens = 5000
limit = 4096
if tokens > limit:
    print("превышен лимит")
    print("текст надо сократить")

print("конец проверки")

if True:
    print("Hello")

x = 7
print(x == 7, x != 7, x > 5, x <= 6)
print(0 < x < 10, 10 < x < 20)
print("a" == "a", "a" < "b", "яблоко" == "Яблоки")

answer = ""
if answer and answer[0] == "D":
    print("started with D")
else:
    print("empty or other begin")

allowed = ["gpt", "claude", "llama"]
print("claude" in allowed, "bert" not in allowed)
print("tok" in "tokens")

text = "  "
if text:
    print("string is not empty")
if text.strip():
    print("after strip has content")
else:
    print("only spaces")

items = []
if items:
    print("items is empty")

if "0":
    print("string is not empty!")

status = 429

if status == 200:
    result = "ok"
elif status == 429:
    result = "too many requests, wait"
elif status >= 500:
    result = "server error, retry"
else:
    result = "other error"
print(result)

n_docs = 1
label = "document" if n_docs == 1 else "documents"
print(f"Found: {n_docs} {label}")

temperature = 1
if temperature >= 0 and temperature <= 2:
    print("Temperature!")

print(not 0 and "yes")  # yes

size = 1000
limit = 100
steps = 0

while size > limit:
    size = size // 2
    steps += 1

print(steps, size)

responses = [503, 429, 200, 200]
attempt = 0

while True:
    status = responses[attempt]
    attempt += 1
    print(f"Попытка {attempt}: статус {status}")
    if status == 200:
        print("success")
        break
    if attempt >= 5:
        print("fail")
        break

for letter in "abc":
    print(letter)

documents = ["intro.txt", "faq.txt", "terms.txt"]
lengths = []
for name in documents:
    lengths.append(len(name))
    print(f"processing: {name}")

print(list(range(5)))
print(list(range(2, 6)))
print(list(range(0, 10, 3)))
print(list(range(5, 0, -1)))

total = 0
for n in [3, 5, 8]:
    total += n
print("sum:", total)

count = 0
for word in "to be or not to be".split():
    if word == "be":
        count += 1
print(f"слово be встретилось {count} раз")

chunks = ["первый кусок", "второй кусок", "третий кусок"]

for i, chunk in enumerate(chunks):
    print(i, chunk)

for number, chunk in enumerate(chunks, start=1):
    print(number, chunk)

docs = ["faq", "terms", "intro"]
scores = [0.91, 0.55, 0.78]

for doc, score in zip(docs, scores, strict=True):
    print(f"{doc}: {score:.2f}")

lines = ["первая", "", "вторая", "#комментарий", "третья"]

for line in lines:
    if not line:
        continue
    if line.startswith("#"):
        break
    print(line)

banned = ["пароль", "ключ"]
text = "это обычный текст"

for word in banned:
    if word in text:
        print("найдено запрещенное слово:", word)
        break
else:
    print("текст чистый")


def classify_status(code: int) -> str:
    if 200 <= code <= 299:
        return "ok"
    elif code == 429:
        return "rate_limit"
    elif 400 <= code <= 499:
        return "client_error"
    elif 500 <= code <= 599:
        return "server_error"
    else:
        return "unknown"


print(classify_status(100) == "unknown")
print(classify_status(429) == "rate_limit")
print(classify_status(200) == "ok")
print(classify_status(299) == "ok")
print(classify_status(499) == "client_error")


def number_lines(lines: list[str]) -> list[str]:
    result: list = []
    number: int = 1
    for line in lines:
        prepared_line = line.strip()
        if not prepared_line:
            continue
        result.append(f"{number}. {prepared_line}")
        number += 1
    return result


print(number_lines(["a", "", " ", " b "]))
print(number_lines([]))


def format_scores(docs: list[str], scores: list[float]) -> list[str]:
    result: list = []
    for doc, score in zip(docs, scores, strict=True):
        result.append(f"{doc}. {score:.2f}")
    return result


print(format_scores(["faq"], [0.91]) == ["faq. 0.91"])
print(format_scores(["faq"], [0.91]) == ["faq. 0.91"])
print(format_scores([], []) == [])

statuses: list = [500, 500, 429, 400, 200]
max_attempts: int = 10


def successfull_attempt(statuses: list[int], max_attempts: int) -> int:
    for attempt, status in enumerate(statuses, start=1):
        if attempt > max_attempts:
            break
        if status == 200:
            return attempt
    return -1


print(successfull_attempt([503, 429, 200], 5) == 3)
print(successfull_attempt([503, 503, 200], 2) == -1)
print(successfull_attempt([503, 503, 500], 5) == -1)


# FUNCTIONS


def ask(question, *, temperature=0.2, max_tokens=256):
    return f"{question} (t={temperature}, max={max_tokens})"


print(ask("Что такое токен ?", temperature=0.2))


def count_words(text: str, lower: bool = False) -> int:
    """Возвращает число слов в тексте

    Args:
        text: исходный текст
        lower: если True, перед расчетом текст приводится к нижнему регистру
    """

    if lower:
        text = text.lower()
    return len(text.split())


print(count_words("раз два три", True))
print(count_words.__doc__)


def show(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)


show(1, 2, 3, model="demo", stream=True)


def join_parts(*parts, sep="\n"):
    return sep.join(parts)


print(join_parts("lalala", "sdasdasd", "sdasdasd"))


def ask(question, *, temperature=0.2, max_tokens=256):
    return f"{question} (t={temperature}, max={max_tokens})"


settings = {"temperature": 0.5, "max_tokens": 128}
print(ask("Что такое токен?", **settings))

numbers = [1, 2, 3]
print(max(*numbers))


# DANGER!
# BAD
# def add_message(text, history=[]):
#     history.append(text)
#     return history
# Значение по умолчанию задается один раз при определении функции, поэтому изменяемый объект как значение по умолчанию
# станет общим для всех вызовов, нужно использовать None и создавать объект внутри функции


# GOOD
def add_message(text, history=None):
    if history is None:
        history = []
    history.append(text)
    return history


add_message("msg1")
add_message("msg2")
print(add_message("msg3"))
print(add_message.__defaults__)

sample = {
    "choices": [{"message": {"content": "Токен это единица текста."}}],
    "usage": {"total_tokens": 59},
}


def parse_response(response: dict) -> tuple[str, int]:
    """Возвращает текст ответа и общее число токенов."""
    choices = response.get("choices", [])
    if not choices:
        text = ""
    else:
        text = choices[0].get("message", {}).get("content", {})
    total = response.get("usage", {}).get("total_tokens", 0)
    return text, total


print(parse_response(sample))
print(parse_response({}))
print(parse_response({"choices": []}))

# Напиши shorten(text, max_len=20, suffix="...").
# Если длина текста не больше max_len, вернуть текст как есть.
# Иначе вернуть начало текста, к которому добавлен suffix,
# так, чтобы итоговая строка была ровно max_len символов.
# Считай, что max_len не меньше длины suffix.
# Примеры: shorten("hello world", 8) даёт "hello..."; shorten("hi", 8) даёт "hi".


def shorten(text: str, max_len: int, suffix: str = "...") -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len - len(suffix)] + suffix


print(shorten("hello world", 8))
print(shorten("hi", 8))
print(shorten("a", 0))


def add_message(text: str, history: list[str] = None) -> list[str]:
    if not history:
        history = [text]
    else:
        history = [*history, text]
    return history


# Напиши join_parts(*parts, sep=" "), которая принимает любое число строк и
# склеивает через sep только непустые (после strip() не пустые) части.
# Сами части в результате тоже очищаются от пробелов по краям.
# Без аргументов результат пустая строка. Параметр sep передаётся только по имени.


def join_parts(*parts: str, sep: str = "") -> str:
    if not parts:
        return ""
    prepared_parts: list[str] = []
    for item in parts:
        item_str: str = item.strip()
        if not item_str:
            continue
        prepared_parts.append(item_str)
    return sep.join(prepared_parts)


print(join_parts("  2132  ", "  312123  ", "   ", sep=" "))
print(join_parts())
print(join_parts(""))
print(join_parts("", sep="-"))


response = {
    "id": "resp-001",
    "model": "demo-model",
    "choices": [
        {
            "index": 0,
            "message": {"role": "assistant", "content": "Токен это единица текста."},
            "finish_reason": "stop",
        }
    ],
    "usage": {"prompt_tokens": 42, "completion_tokens": 17, "total_tokens": 59},
}

# Напиши parse_response(response). Она принимает словарь,
# похожий на ответ LLM API (структура как в уроке),
# и возвращает кортеж (text, total_tokens):

# text это response["choices"][0]["message"]["content"];
# total_tokens это response["usage"]["total_tokens"].
# Данные бывают неполными: если choices нет или список пуст, текст это пустая строка;
# если нет message, content или usage, подставляются "" и 0 соответственно.
# Функция не должна падать на таких данных.


def parse_response(response: dict) -> tuple[str, int]:
    choices = response.get("choices", [])
    if not choices:
        text = ""
    else:
        text = choices[0].get("message", {}).get("content", {})
    total = response.get("usage", {}).get("total_tokens", 0)
    return text, total


print(parse_response(response))
print(parse_response({}))

# LISTS, TUPLE, DICT, SET

chunks = ["one", "two", "three"]
chunks.append("four")
chunks.insert(0, "zero")
print(chunks.pop())
print(chunks.pop(-1))
print(chunk)

nums = [3, 1, 2]
result = nums.sort()  # sort сортирует текущий список и возвращает None!
print(sorted(nums))  # возвращает новый отсортированный список

config = {"model": "demo", "temperature": 0.5}
for key in config:
    print(key)

print(config.items())
for key, value in config.items():
    print(f"{key}={value}")

print(list(config.keys()), list(config.values()))

text = "to be or not to be"
counts = {}

for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)

chunks = [("faq.txt", "a"), ("terms.txt", "b"), ("faq.txt", "c")]
by_source = {}

for source, text in chunks:
    by_source.setdefault(source, []).append(text)
print(by_source)

by_source = defaultdict(list)
for source, text in chunks:
    by_source[source].append(text)

print(dict(by_source))

tags = {"nlp", "llm", "nlp", "rag"}
print(len(tags), "llm" in tags)
print("tags:", tags)

a = {1, 2, 3}
b = {3, 4}
print(sorted(a | b))
print(sorted(a & b))
print(sorted(a - b))

# list - когда последовательность однотипных элементов
# tuple - фиксированная группа значений, ключ словаря
# dict - значения по имени, счётчики, группы
# set - уникальный, быстрый поиск

# поверхностная копия! копирует только верхний уровень объектов, вложенные не копируются
# для вложенных нужен deepcopy
original = [1, 2, 3]
copy1 = original.copy()
copy2 = list(original)
copy3 = original[:]
copy1.append(99)
print(original, copy1)
print(original == copy2 == copy3, original is copy2)

rows = [[0, 0]] * 2
# не скопирует, а создаст список из двух ссылок
rows[0][0] = 1

words = ["token", "a", "embedding", "llm"]
print(sorted(words))

upper_words = [
    item.upper() if len(item) % 2 == 0 else item for item in words if len(item) % 2 == 0
]
# условие if cond else cond ДО for определяет какой элемент попадет в результат
# условие if после for фильтрует элементы
# здесь мы применяем upper только для строк четной длины и оставляем в списке только четные строки

words = ["b", "a", "b", "c", "a", "d", "e", "z", "b", "a", "t"]


def dedupe1(items: list[str]) -> list[str]:
    orders = {}
    for index, l in enumerate(words):
        if orders.get(l) is None:
            orders[l] = index

    return sorted(orders, key=lambda item: orders[item])


def dedupe2(items: list[str]) -> list[str]:
    seen = set()
    result = []
    for item in items:
        if not item in seen:
            seen.add(item)
            result.append(item)
    return result


print(dedupe1(words))
print(dedupe2(words))


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    result = []
    if not text:
        return result
    words = text.lower().split()
    count_words = {}
    for word in words:
        count_words[word] = count_words.get(word, 0) + 1
    result = list(count_words.items())
    return sorted(result, key=lambda item: (-item[1], item[0]))[:n]


assert top_words("to be or not to be", 2) == [("be", 2), ("to", 2)]
assert top_words("", 2) == []

text = "a b c d e"

words = text.split()
size = 3
print(words)


print(chunks)


def chunk_words(text: str, size: int) -> list[str]:
    result = []
    if size < 1:
        raise ValueError("Size should be greater than 1")
    if not text:
        return result
    words = text.split()
    for start in range(0, len(words), size):
        words_item = " ".join(words[start : start + size])
        result.append(words_item)
    return result


print(chunk_words("a b c d e", 2))


def group_by_source(chunks: list[dict[list, str]]) -> dict[str, list[str]]:
    result = {}
    if not chunks:
        return result
    for item in chunks:
        result.setdefault(item["source"], []).append(item["text"])
    return result


# {"a": ["1", "3"], "b": ["2"]}.
data = [
    {"source": "a", "text": "1"},
    {"source": "b", "text": "2"},
    {"source": "a", "text": "3"},
]
print(group_by_source(data))

with open("notes.txt", "w+", encoding="utf-8") as file:
    file.write("первая строка\n")
    file.write("вторая строка\n")

with open("notes.txt", encoding="utf-8") as file:
    text = file.read()

with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

print(repr(text))

fake_file = io.StringIO("first line\nsecond line\n")
print([line.strip() for line in fake_file])

p = Path("data") / "docs" / "faq.txt"
print(p)
print(p.name, p.stem, p.suffix, p.parent)
print(p.with_suffix(".md"))


from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmp:
    folder = Path(__file__).parent.parent / "docs"
    folder.mkdir(parents=True, exist_ok=True)

    (folder / "a.txt").write_text("alpha\n", encoding="utf-8")
    (folder / "b.txt").write_text("beta\n", encoding="utf-8")
    (folder / "skip.md").write_text("md\n", encoding="utf-8")

    print((folder / "a.txt").read_text(encoding="utf-8").strip())
    print((folder / "a.txt").exists(), (folder / "zzz.txt").exists())
    for path in sorted(folder.glob("*.txt")):
        print(path.name)

print("Current running path", Path.cwd())
print(f"{__file__} path", Path(__file__).parent)

folder = Path(__file__).parent / "out"
folder.mkdir(parents=True, exist_ok=True)
(folder / "lala.txt").write_text("asdasdasdasasda\n", encoding="utf-8")
content = (folder / "lala.txt").read_text(encoding="utf-8").strip()
print(content)

files = Path("playground").glob("*.py")
print(sorted(files))

try:
    with open("missing.txt", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    text = ""
    print("File not found")


def parse_count(raw):
    try:
        count = int(raw)
    except ValueError:
        print("не число", repr(raw))
        return None
    else:
        print("всё ок")
        return count
    finally:
        print("проверка закончена")


print(parse_count("1"))


class ConfigError(Exception):
    """Конфигурация сервиса некорректна"""


def load_setting(config, key):
    try:
        return config[key]
    except KeyError:
        raise ConfigError(f"нет настройки {key!r}") from None


try:
    load_setting({"model": "demo"}, "api_key")
except ConfigError as error:
    print(type(error).__name__, error)

import json

raw = '{"model": "demo", "stop": ["\\n"], "stream": false, "seed": null}'

data = json.loads(raw)
print(data["stream"] is False, data["seed"] is None)

text = json.dumps({"answer": "Привет", "tokens": 34})
print(text)
print(json.dumps(json.loads(text), ensure_ascii=False, indent=2))

tasks = [{"id": 1, "title": "прочитать урок", "done": False}]

path = Path("tasks.json")
with path.open("w", encoding="utf-8") as f:
    json.dump(tasks, f, ensure_ascii=False, indent=2)

with path.open(encoding="utf-8") as f:
    loaded = json.load(f)

print(loaded == tasks)

import csv

source = io.StringIO('doc,score\nfaq,0.9\n"terms, v2",0.5\n')

for row in csv.DictReader(source):
    print(row)


def read_clean_lines(path: Path) -> list[str]:
    result = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            prepared_line = line.strip()
            if not prepared_line or prepared_line.startswith("#"):
                continue
            result.append(prepared_line)
    return result


with open("test.txt", "w", encoding="utf-8") as file:
    source_file = io.StringIO("# this comment\nThis text for read!\n")
    file.write(source_file.getvalue())

path = Path(__file__).parent.parent / "test.txt"
print(read_clean_lines(path))

data = {"data": "data", "content": "text"}

from typing import Any


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


save_json(Path(__file__).parent.parent / "test.json", data)

with open("tasks.json", "w", encoding="utf-8") as file:
    tasks = [
        {"id": 1, "title": "Task1", "done": False},
        {"id": 2, "title": "Task2", "done": True},
        {"id": 3, "title": "Task3", "done": True},
    ]
    json.dump(tasks, file, ensure_ascii=False, indent=2)


def load_json_list(path: Path) -> list:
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


print(load_json_list(Path(__file__).parent.parent / "tasks.json"))

from typing import TextIO

stream = io.StringIO(
    'doc,score\nfaq,0.1\nfaq,0.2\nfaq,0.5\nfaq, \n\nfaq,sdasdasd\n"terms, v2",0.5\n'
)


def read_scores(stream: TextIO) -> dict[str, float]:
    result = {}
    for row in csv.DictReader(stream):
        score = row["score"].strip()
        if not score:
            continue
        result.setdefault(row["doc"], 0)
        try:
            score = float(row["score"])
        except ValueError:
            continue
        result[row["doc"]] += score
    return result


print(read_scores(stream))
