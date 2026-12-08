import os
import sys

from dotenv import load_dotenv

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
