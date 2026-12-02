d = {"Шевченко": 92, "Коваль": 74, "Бондар": 92, "Ткач": 58}

items = list(d.items())
n = len(items)

for i in range(n - 1):
    for j in range(n - 1 - i):
        name1, bal1 = items[j]
        name2, bal2 = items[j + 1]
        if bal1 < bal2 or (bal1 == bal2 and name1 > name2):
            items[j], items[j + 1] = items[j + 1], items[j]

print(items)
print("Структура: dict для зберігання і list із tuple для сортування, складність: O(n^2).")