import csv
import os

os.makedirs("demo", exist_ok=True)
with open("demo/students.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["прізвище", "бал"])
    w.writerow(["Шевченко", 92])
    w.writerow(["Коваль", 74])
    w.writerow(["Бондар", "не_число"])
    w.writerow(["Ткач", 58])


def load_students_csv(path):
    students = {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, None)
            for row in reader:
                if len(row) >= 2:
                    name = row[0]
                    try:
                        bal = int(row[1])
                        students[name] = bal
                    except ValueError:
                        print("Пропущено рядок з некоректним балом:", row)
        if len(students) == 0:
            return students, 0
        avg = sum(students.values()) / len(students)
        return students, round(avg, 2)
    except FileNotFoundError:
        return "Помилка: файл не знайдено"


print("Результат:", load_students_csv("demo/students.csv"))
