a = [3, 1, 4, 1, 5, 9, 2, 6, 5]

# Спосіб 1: через set
s_uniq = set(a)

# Спосіб 2: зі збереженням порядку
list_uniq = []
seen = set()
for x in a:
    if x not in seen:
        seen.add(x)
        list_uniq.append(x)

print("Через set:", s_uniq)
print("Зі збереженням порядку:", list_uniq)
print("Структура: set (перевірка входження O(1)), складність: O(n).")
