steps = 0


def quick_sort(a):
    global steps
    steps = steps + 1
    if len(a) <= 1:
        return a
    pivot = a[0]  # беремо перший елемент як опорний
    less = []
    equal = []
    greater = []
    for x in a:
        if x < pivot:
            less.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            greater.append(x)
    return quick_sort(less) + equal + quick_sort(greater)


tests = [
    ("A", [5, 2, 9, 1, 5, 6]),
    ("B (гірший випадок)", [1, 2, 3, 4, 5]),
    ("C (гірший випадок)", [5, 4, 3, 2, 1]),
    ("D", []),
    ("E", [7]),
]

for name, data in tests:
    steps = 0
    res = quick_sort(data)
    print(name, ":", res, "| викликів рекурсії:", steps)

print("Пояснення: якщо опорним брати перший елемент, то на вже відсортованих B або C одна з частин завжди порожня — складність падає до O(n^2).")
