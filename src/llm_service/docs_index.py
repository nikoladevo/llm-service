"""Это учебный пример с багами для review. Ошибки сделаны намеренно"""

import asyncio
import sqlite3
import time


def log_calls(func):
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)

    return wrapper


@log_calls
def load_documents(path):
    """Читает документы из файла: по одному на строку."""
    f = open(path, encoding="utf-8")  # noqa: SIM115
    lines = f.read().splitlines()
    return lines


def make_chunks(text, size, chunks=[]):  # noqa: B006
    words = text.split()
    for i in range(0, len(words), size):
        chunks.append(" ".join(words[i : i + size]))
    return chunks


def clean(docs):
    for d in docs:
        if d.strip() != "":
            yield d.strip().lower()


def stats(docs):
    cleaned = clean(docs)
    total = len(list(cleaned))
    longest = max(cleaned, key=len)
    return total, longest


def save_chunk(conn, doc_id, text):
    conn.execute("INSERT INTO chunks (doc_id, text) VALUES (?, ?)", (doc_id, text))
    conn.commit()


def find_chunks(conn, word):
    cur = conn.execute("SELECT text FROM chunks WHERE text LIKE ?", (f"%{word}%",))
    return [row[0] for row in cur.fetchall()]


def read_count(raw):
    try:
        return int(raw)
    except:  # noqa: E722
        return None


async def fetch_embedding(text):
    time.sleep(1)  # noqa: ASYNC251
    return [len(text), 0.0]


async def embed_all(texts):
    results = []
    for t in texts:
        results.append(await fetch_embedding(t))
    return results


def main():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE chunks (doc_id INTEGER, text TEXT)")
    docs = ["Hello world", "", "  Another doc  "]
    print(stats(docs))
    save_chunk(conn, 1, "it's a test")
    print(read_count("abc") == None)
    print(asyncio.run(embed_all(docs)))


if __name__ == "__main__":
    main()
