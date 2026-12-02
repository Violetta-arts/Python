import os

os.makedirs("demo", exist_ok=True)
with open("demo/broken.txt", "w", encoding="utf-8") as f:
    f.write("10 abc 7 3.5 25 -- 14")


def sum_valid_tokens(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            tokens = f.read().split()

        total = 0
        bad_positions = []
        for i in range(len(tokens)):
            try:
                num = float(tokens[i])
                total = total + num
            except ValueError:
                bad_positions.append(i)

        return total, bad_positions
    except FileNotFoundError:
        return "Помилка: файл не знайдено"


suma, errors = sum_valid_tokens("demo/broken.txt")
print("Сума коректних чисел:", suma)
print("Позиції помилкових токенів:", errors)