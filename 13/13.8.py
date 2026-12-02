import json
import os

os.makedirs("demo", exist_ok=True)


def save_and_check_json(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        with open(path, "r", encoding="utf-8") as f:
            loaded = json.load(f)

        return loaded, data == loaded
    except FileNotFoundError:
        return "Помилка: файл не знайдено"
    except ValueError:
        return "Помилка: некоректний формат JSON"


students = {"Шевченко": 92, "Коваль": 74, "Ткач": 58}
loaded_data, is_same = save_and_check_json("demo/students.json", students)
print("Прочитані дані:", loaded_data)
print("Дані збігаються:", is_same)
