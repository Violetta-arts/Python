students = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]

d = {}
for name, bal in students:
    d[name] = bal

best_name = students[0][0]
worst_name = students[0][0]

for name, bal in d.items():
    if bal > d[best_name]:
        best_name = name
    if bal < d[worst_name]:
        worst_name = name

print(f"найкращий: {best_name} ({d[best_name]}), найгірший: {worst_name} ({d[worst_name]})")
print("Структура: tuple для вхідних пар і dict для пошуку за прізвищем, складність: O(n).")