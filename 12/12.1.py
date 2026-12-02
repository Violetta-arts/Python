s = "абракадабра"
counts = {}

for c in s:
    if c != " ":
        counts[c] = counts.get(c, 0) + 1

items = list(counts.items())
for i in range(len(items) - 1):
    for j in range(len(items) - 1 - i):
        if items[j][1] < items[j + 1][1]:
            items[j], items[j + 1] = items[j + 1], items[j]

for k, v in items[:3]:
    print(f"{k}:{v}", end=" ")
print()
print("Структура: dict (доступ за ключем O(1)), складність: O(n + k^2).")
