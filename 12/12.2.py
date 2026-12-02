text = "алгоритм це послідовність дій алгоритм має бути скінченним"
words = text.split()
counts = {}

for w in words:
    counts[w] = counts.get(w, 0) + 1

for w, k in counts.items():
    if k > 1:
        print(w, "->", k)

print("Структура: dict (ключ — слово, значення — кількість), складність: O(n).")