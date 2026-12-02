def read_int(prompt, fake_inputs):
    idx = 0
    while idx < len(fake_inputs):
        raw = fake_inputs[idx]
        idx = idx + 1
        print(prompt, raw)
        try:
            return int(raw)
        except ValueError:
            print("Помилка: введіть ціле число!")
    return None


inputs = ["abc", "3.14", "", "42"]
res = read_int("Введіть ціле число:", inputs)
print("Отримане значення:", res)