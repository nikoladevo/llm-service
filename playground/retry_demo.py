RESPONSES = [503, 429, 503, 200]
MAX_ATTEMPTS = 3

for attempt, code in enumerate(RESPONSES, start=1):
    if attempt > MAX_ATTEMPTS:
        print("превышено кол-во попыток")
        break
    print(f"попытка {attempt}: статус {code}")
    if code == 200:
        print("успех")
        break
    if code == 429 or 500 <= code <= 599:
        continue
    print(f"неизвестный статус: {code}, немедленная остановка")
    break
