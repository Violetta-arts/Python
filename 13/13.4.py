import os
from datetime import datetime

os.makedirs("demo", exist_ok=True)


def add_log(path, message):
    try:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"[{now}] {message}\n")

        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "Помилка: файл не знайдено"


add_log("demo/log.txt", "Запуск програми")
print(add_log("demo/log.txt", "Додано ще один запис"))