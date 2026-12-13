def dedupe(items: list[str]) -> list[str]:
    """Убирает дубликаты, сохраняя порядок"""
    seen = set()
    result = []
    for item in items:
        if not item in seen:
            seen.add(item)
            result.append(item)
    return result


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """Самые частые слова. Возвращает список самых встречающихся слов в тексте"""
    result = []
    if not text:
        return result
    words = text.lower().split()
    count_words = {}
    for word in words:
        count_words[word] = count_words.get(word, 0) + 1
    result = list(count_words.items())
    return sorted(result, key=lambda item: (-item[1], item[0]))[:n]


def chunk_words(text: str, size: int) -> list[str]:
    """Разбивает текст на чанки по size слов"""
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


def group_by_source(chunks: list[dict[list, str]]) -> dict[str, list[str]]:
    """Группирует чанки по источнику"""
    result = {}
    if not chunks:
        return result
    for item in chunks:
        result.setdefault(item["source"], []).append(item["text"])
    return result
