import copy

a = [1, 2, 3, 4, 5]
b = a
b.append(6)

print(f"a: {a}")
print(f"b: {b}")
print()

a = [1, 2, 3, 4, 5, [1, 2]]
a_copy = a.copy()
a_copy[-1].append(3)
print(f"a: {a}")
print(f"a_copy: {a_copy}")
print()

fixed_a_copy = copy.deepcopy(a)
fixed_a_copy[-1].append(4)
print(f"a: {a}")
print(f"fixed_a_copy: {fixed_a_copy}")

test_items = [
    {
        "choices": [
            {"message": {"content": "Lorem Ipsum"}},
            {"message": {"content": "Contrary to popular"}},
        ],
        "usage": {"total_tokens": 29},
    },
    {
        "choices": [{"message": {"content": "letters, as opposed to using"}}],
        "usage": {"total_tokens": 30},
    },
    {
        "choices": [{"message": {"content": "There are many variations"}}],
        "usage": {"total_tokens": 12},
    },
    {
        "choices": [{"message": {"content": ""}}],
        "usage": {"total_tokens": 0},
    },
]


def summarize_content(items) -> tuple[int, list[str]]:
    """Возвращает суммарное число токенов и тексты, отсортированные по длине"""
    total_tokens = 0
    texts = []
    for item in items:
        total_tokens += item.get("usage", {}).get("total_tokens", 0)
        choices = item.get("choices", [])
        contents = [
            choice_item.get("message", {}).get("content", "") for choice_item in choices
        ]
        texts.extend(contents)
    return total_tokens, sorted(texts, key=len)


print(summarize_content(test_items))
