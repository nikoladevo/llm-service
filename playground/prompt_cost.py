PRICE_PER_1K = 0.002
BATCH_SIZE = 32

context = "Токен это единица текста, которую обрабатывает модель."
question = input("Введите ваш вопрос:")
tokens = int(input("Введите кол-во токенов в ответе:"))
total_questions = 100
batches = (total_questions + BATCH_SIZE - 1) // BATCH_SIZE

prompt = f"""Ответь, используя только контекст.

Контекст:
{context}

Вопрос: {question}
Токенов: {tokens}
"""

print(prompt)
print(f"Стоимость: {PRICE_PER_1K:.4f}")
print(f"Число символов: {len(question)}")
print(f"Кол-во батчей: {batches}")
