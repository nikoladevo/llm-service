def count_words(text: str) -> int:
    return len(text.split())


def truncate(text: str, limit: int) -> str:
    if limit < 0:
        raise ValueError("limit must be >= 0")
    return text if len(text) <= limit else text[:limit]
