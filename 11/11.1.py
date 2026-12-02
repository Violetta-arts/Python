def selection_sort(arr):
    a = arr[:]
    n = len(a)
    porivnyan = 0
    obminiv = 0
    for i in range(n - 1):
        mi = i
        for j in range(i + 1, n):
            porivnyan = porivnyan + 1
            if a[j] < a[mi]:
                mi = j
        if mi != i:
            temp = a[i]
            a[i] = a[mi]
            a[mi] = temp
            obminiv = obminiv + 1
    return a, porivnyan, obminiv


tests = [
    ("A", [5, 2, 9, 1, 5, 6]),
    ("B", [1, 2, 3, 4, 5]),
    ("C", [5, 4, 3, 2, 1]),
    ("D", []),
    ("E", [7]),
]

for name, data in tests:
    res, p, o = selection_sort(data)
    print(name, ":", res, "| порівнянь:", p, "| обмінів:", o)
