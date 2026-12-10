def shorten(text: str, max_len: int, suffix: str = "...") -> str:
    """Обрезает текст до max_len"""
    if len(text) <= max_len:
        return text
    return text[: max_len - len(suffix)] + suffix


def add_message(text: str, history: list[str] | None = None) -> list[str]:
    """Добавляет сообщение в историю"""
    if not history:
        history = [text]
    else:
        history = [*history, text]
    return history


def join_parts(*parts: str, sep: str = "") -> str:
    """Склеивает несколько частей промпта в одну строку"""
    if not parts:
        return ""
    prepared_parts: list[str] = []
    for item in parts:
        item_str = item.strip()
        if not item_str:
            continue
        prepared_parts.append(item_str)
    return sep.join(prepared_parts)


def parse_response(response: dict) -> tuple[str, int]:
    """Возвращает текст из ответа модели и кол-во токенов"""
    choices = response.get("choices", [])
    if not choices:
        text = ""
    else:
        text = choices[0].get("message", {}).get("content", {})
    total = response.get("usage", {}).get("total_tokens", 0)
    return text, total


if __name__ == "__main__":
    assert shorten("hello world", 8) == "hello..."
    assert shorten("hello world", 50) == "hello world"
    assert shorten("hello world", 11) == "hello world"
    assert shorten("hi", 8) == "hi"
    assert shorten("", 8) == ""
    assert shorten("", 0) == ""

    assert add_message("msg", []) == ["msg"]
    assert add_message("msg") == ["msg"]

    assert join_parts(" text1  ", "", "text2") == "text1text2"
    assert join_parts(" text1  ", "", "text2", sep=" ") == "text1 text2"
    assert join_parts(sep=" ") == ""
    assert join_parts("", sep=" ") == ""

    assert parse_response({}) == ("", 0)

    sample = {
        "choices": [{"message": {"content": "Токен это единица текста."}}],
        "usage": {"total_tokens": 59},
    }
    assert parse_response(sample) == ("Токен это единица текста.", 59)

    print(shorten("hello world", 8))
    print(repr(shorten("", 0)))
    print()

    print(add_message("msg", []))
    print(add_message("msg"))
    print()

    print(join_parts(" text1  ", "", "text2", sep=" "))
    print(repr(join_parts("")))
    print()

    print(parse_response({}))
    print(parse_response(sample))

    def bad_add_message(text: str, history: list[str] = []) -> list[str]:
        history.append(text)
        return history

    print(bad_add_message("msg1"))
    print(bad_add_message("msg1"))

    # Функция bad_add_message вернула некорректный результат, history накапливается при каждом вызове без
    # аргумента history
    # Это происходит потому что список создается один раз при определеении функции и становится общим
    # для всех последующих вызовов. Тоже самое будет происходить если указать значением по умолчанию любой
    # изменяемый тип данных (список, словарь, множество)
    # Чтобы исправить достаточно задать значение None и создать объект внутри функции
    def good_add_message(text: str, history: list[str] | None = None) -> list[str]:
        if history is None:
            history = [text]
        else:
            history = [*history, text]
        return history
