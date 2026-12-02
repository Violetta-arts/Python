students = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]

groups = {}
for name, bal in students:
    if bal >= 90:
        grade = "A"
    elif bal >= 82:
        grade = "B"
    elif bal >= 74:
        grade = "C"
    elif bal >= 64:
        grade = "D"
    elif bal >= 60:
        grade = "E"
    elif bal >= 35:
        grade = "FX"
    else:
        grade = "F"

    if grade not in groups:
        groups[grade] = []
    groups[grade].append(name)

print(groups)
print("Структура: dict зі списками у значеннях (оцінка -> список прізвищ), складність: O(n).")