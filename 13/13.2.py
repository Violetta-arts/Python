import os

os.makedirs("demo", exist_ok=True)
with open("demo/text.txt", "w", encoding="utf-8") as f:
    f.write("Перший рядок тексту\nДругий рядок українською\nТретій рядок")


def wc_stats(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        lines = text.splitlines()
        words = text.split()
        return len(lines), len(words), len(text)
    except FileNotFoundError:
        return "Помилка: файл не знайдено"


print("Статистика (рядки, слова, символи):", wc_stats("demo/text.txt"))
