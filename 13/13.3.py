import os

os.makedirs("demo", exist_ok=True)


def write_and_read_table(path, n):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"{'n':>4} {'n^2':>6} {'n^3':>8}\n")
            for i in range(1, n + 1):
                f.write(f"{i:>4} {i ** 2:>6} {i ** 3:>8}\n")

        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "Помилка: шлях не знайдено"


print(write_and_read_table("demo/table.txt", 5))