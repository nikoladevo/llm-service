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


def classify_status(code: int) -> str:
    if 200 <= code <= 299:
        return "ok"
    if code == 429:
        return "rate_limit"
    if 400 <= code <= 499:
        return "client_error"
    if 500 <= code <= 599:
        return "server_error"
    return "unknown"


for attempt, code in enumerate(RESPONSES, start=1):
    if attempt > MAX_ATTEMPTS:
        print("превышено кол-во попыток")
        break
    print(f"попытка {attempt}: статус {code}")

    status: str = classify_status(code)
    if status == "ok":
        print("успех")
        break
    if status == "unknown":
        print(f"неизвестный статус: {code}, немедленная остановка")
        break
