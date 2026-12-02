import os

os.makedirs("demo", exist_ok=True)
with open("demo/numbers.txt", "w", encoding="utf-8") as f:
    f.write("10 -3 7 0 25 -8 14")


def analyze_numbers(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            parts = f.read().split()
            nums = []
            for x in parts:
                nums.append(int(x))
        if len(nums) == 0:
            return "Файл порожній"
        return sum(nums), len(nums), max(nums), min(nums)
    except FileNotFoundError:
        return "Помилка: файл не знайдено"
    except ValueError:
        return "Помилка: у файлі є некоректні числа"


print("Існуючий файл:", analyze_numbers("demo/numbers.txt"))
print("Неіснуючий файл:", analyze_numbers("demo/no_such_file.txt"))
